from omegaconf import OmegaConf
from openpyxl.workbook import Workbook
from openpyxl.styles import PatternFill, Alignment, Font
from openpyxl.utils import get_column_letter
from openpyxl.styles import Border, Side

from experiment_set import ExperimentSet


class ExcelGenerator:
    def __init__(self, camera_set_filename: str, doe_set_filename: str) -> None:
        self.camera_set_filename = camera_set_filename
        self.doe_set_filename = doe_set_filename

        self.load()

    def load(self):
        self.camera_parameters = {}
        conf = OmegaConf.load(self.camera_set_filename)
        for el in conf:
            self.camera_parameters[str(el)] = conf[str(el)]
        print(self.camera_parameters)

    def generate_excel(self, filename: str) -> None:
        self.wb = Workbook()
        self.generate_cap()
        self.add_experiments()
        self.wb.save(filename)

    def add_experiments(self):
        ws = self.wb.active
        self.experiment_set = ExperimentSet()
        self.experiment_set.create_N_list(8)
        for i in range(len(self.experiment_set.points)):
            for j in range(len(self.experiment_set.parameters)):
                parameter_name = self.experiment_set.parameters[j]
                column = self.parameters_column[parameter_name]
                row = i+2+self.max_y_number
                print(i,j)
                ws.cell(row=row, column=column, value=self.experiment_set.param_points[i][j])


    def generate_cap(self):
        ws = self.wb.active

        self.max_x_number = 0
        self.max_y_number = 0
        self.parameters_column = {}
        for parameter in self.camera_parameters:
            self.parameters_column[parameter] = self.max_x_number + 1
            self.max_x_number += 1
            self.max_y_number = max(self.max_y_number, len(self.camera_parameters[parameter]))
            for i in range(len(self.camera_parameters[parameter])):
                ws.cell(row=i + 1, column=self.parameters_column[parameter], value=self.camera_parameters[parameter][i])

        thin_border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )
        bold_font = Font(bold=True)

        for i in range(self.max_x_number):

            cell = ws.cell(row=1, column=i + 1)
            cell.font = bold_font
            for j in range(self.max_y_number):
                cell = ws.cell(row=j + 1, column=i + 1)
                cell.fill = PatternFill(start_color='CDFFCC', end_color='CDFFCC', fill_type='solid')
                cell.alignment = Alignment(horizontal='center', vertical='center')
                cell.border = thin_border

        for parameter in self.camera_parameters:
            start_row = len(self.camera_parameters[parameter])
            end_row = self.max_y_number + 1
            ws.merge_cells(start_row=start_row, start_column=self.parameters_column[parameter],
                           end_row=end_row, end_column=self.parameters_column[parameter])

        auto_adjust_column_width(ws)






def auto_adjust_column_width(worksheet):
    for col in worksheet.columns:
        max_length = 0
        column_letter = get_column_letter(col[0].column)
        for cell in col:
            try:
                # Преобразуем значение ячейки в строку для подсчёта длины
                if cell.value is not None:
                    length = len(str(cell.value))
                    if length > max_length:
                        max_length = length
            except:
                pass
        # Устанавливаем ширину с небольшим запасом (например, +2)
        adjusted_width = (max_length + 2) * 1.2  # Коэффициент для учёта ширины шрифта
        worksheet.column_dimensions[column_letter].width = adjusted_width