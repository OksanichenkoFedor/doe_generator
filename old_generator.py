import numpy as np
from openpyxl import load_workbook
from openpyxl.styles import PatternFill


Y_cl2 = [0.0, 1.00] #Доля
U = [200, 600] #Вт
P = [0.4,2] #Па
t = 60
W = [600, 1200] #Вт
MAIN_NUMBER = [4, 3, 3, 3]

if min(MAIN_NUMBER)<3:
    raise Exception("Too small MAIN_NUMBER: ", MAIN_NUMBER)


def delete_rows_below(curr_sheet, start_row):
    max_row = curr_sheet.max_row
    for row in range(max_row, start_row - 1, -1):
        curr_sheet.delete_rows(row)

workbook = load_workbook('data/excel_doe/start.xlsx')
#workbook = load_workbook('recipe_oksanichenko.xlsx')
original_sheet = workbook['Start list']


def get_point(int_y_cl2, int_u, int_p, int_w):
    y_cl2 = int_y_cl2 * (1.0 / (MAIN_NUMBER[0]-1.0)) * (Y_cl2[1] - Y_cl2[0]) + Y_cl2[0]
    j_ar = 0.0
    j_cl2 = round((28.0) * 4 * y_cl2) * 0.25
    j_hbr = 28.0 - j_ar - j_cl2
    u = 10 * round(0.1 * (int_u * (U[1] - U[0]) * (1.0 / (MAIN_NUMBER[1]-1.0)) + U[0]))
    p = int_p * (P[1] - P[0]) * (1.0 / (MAIN_NUMBER[2]-1.0)) + P[0]
    w = 10 * round(0.1 * (int_w * (W[1] - W[0]) * (1.0 / (MAIN_NUMBER[3]-1.0)) + W[0]))
    return j_ar, j_cl2, j_hbr, u, w, p

def create_N_list(number_points):
    print("---")
    print("Start: N =", number_points)
    points = []
    unreach_max = True
    unreach_min_borders = True
    max_num_unique = MAIN_NUMBER[0]*MAIN_NUMBER[1]*MAIN_NUMBER[2]+MAIN_NUMBER[3]-1
    new_sheet = workbook.copy_worksheet(original_sheet)
    new_sheet.title = str(number_points) + " points"  # Обязательно меняем название

    yellow_fill = PatternFill(start_color='FFFF00',  # Желтый цвет в HEX
                              end_color='FFFF00',
                              fill_type='solid')
    n = 0
    for i in range(number_points):
        num1, num2 = 8 + i * 8, 9 + i * 8
        if i == 0:
            curr_point = (0,0,0,0)
            curr_t = 0
        elif i>=1 and i<=MAIN_NUMBER[3]:
            curr_point = (int(0.5*(MAIN_NUMBER[0]-1)), int(0.5*(MAIN_NUMBER[1]-1)), int(0.5*(MAIN_NUMBER[2]-1)), i-1)
            curr_t = t
        elif (i>MAIN_NUMBER[3] and i<=MAIN_NUMBER[3]+2**3) and number_points>=1+MAIN_NUMBER[3]+2**3:
            if unreach_min_borders:
                print("Reach minimum borders")
                unreach_min_borders = False
            unfound = True
            while unfound:
                curr_point = (np.random.randint(0, 2)*(MAIN_NUMBER[0]-1),
                              np.random.randint(0, 2)*(MAIN_NUMBER[1]-1),
                              np.random.randint(0, 2)*(MAIN_NUMBER[2]-1),
                              int(0.5*(MAIN_NUMBER[3]-1)))
                if not (curr_point in points):
                    unfound = False
                    n += 1
        else:
            unfound = True
            while unfound:
                curr_point = (np.random.randint(0, MAIN_NUMBER[0]), np.random.randint(0, MAIN_NUMBER[1]),
                              np.random.randint(0, MAIN_NUMBER[2]), int(0.5*(MAIN_NUMBER[3]-1)))
                if not (curr_point in points):
                    unfound = False
                    n += 1
                elif i>max_num_unique:
                    unfound = False
                    if unreach_max:
                        print("Too much points")
                        unreach_max = False
            curr_t = t

        points.append(curr_point)
        j_ar, j_cl2, j_hbr, u, w, p = get_point(*curr_point)
        #print(j_ar, j_cl2, j_hbr, u, w, p, curr_t)
        new_sheet['I' + str(num1)], new_sheet['I' + str(num2)] = j_cl2, j_cl2
        new_sheet['I' + str(num1)].fill = yellow_fill
        new_sheet['I' + str(num2)].fill = yellow_fill
        new_sheet['K' + str(num1)], new_sheet['K' + str(num2)] = j_hbr, j_hbr
        new_sheet['K' + str(num1)].fill = yellow_fill
        new_sheet['K' + str(num2)].fill = yellow_fill
        new_sheet['O' + str(num1)], new_sheet['O' + str(num2)] = j_ar, j_ar
        new_sheet['O' + str(num1)].fill = yellow_fill
        new_sheet['O' + str(num2)].fill = yellow_fill
        new_sheet['U' + str(num1)], new_sheet['U' + str(num2)] = p, p
        new_sheet['U' + str(num1)].fill = yellow_fill
        new_sheet['U' + str(num2)].fill = yellow_fill
        new_sheet['X' + str(num1)], new_sheet['X' + str(num2)] = w, w
        new_sheet['X' + str(num1)].fill = yellow_fill
        new_sheet['X' + str(num2)].fill = yellow_fill
        new_sheet['Z' + str(num1)], new_sheet['Z' + str(num2)] = u, u
        new_sheet['Z' + str(num1)].fill = yellow_fill
        new_sheet['Z' + str(num2)].fill = yellow_fill
        new_sheet['AD' + str(num1)], new_sheet['AD' + str(num2)] = curr_t, curr_t
        new_sheet['AD' + str(num1)].fill = yellow_fill
        new_sheet['AD' + str(num2)].fill = yellow_fill
    delete_rows_below(new_sheet, 5 + 8 * number_points)
    print("Filled",n+1,"from",str(max_num_unique-2)+":",str(round(100.0*(n+1.0)/(max_num_unique-MAIN_NUMBER[3]+1)))+"%")
N_points = [5,7,10,12,15,20,25,30,40]
for n in N_points:
    create_N_list(n)
workbook.remove(original_sheet)
workbook.save('recipe_oksanichenko.xlsx')