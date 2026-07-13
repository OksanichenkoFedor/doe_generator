from excel_generator import ExcelGenerator

a = ExcelGenerator("../data/camera_description/poly_si.yaml",
                  "../data/experiment_description/cl2_hbr_ar.yaml")

a.generate_excel("../data/excel_doe/cl2_hbr_ar.xlsx")