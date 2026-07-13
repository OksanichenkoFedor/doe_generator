import numpy as np


class ExperimentSet:
    def __init__(self):
        self.Y_cl2 = [0.0, 1.00]  # Доля
        self.W_dc = [200, 600]  # Вт
        self.P = [0.4, 2]  # Па
        self.t = 60
        self.W_ip = [600, 1200]  # Вт
        self.MAIN_NUMBER = [4, 3, 3, 3]
        self.parameters = ["Ar", "Cl2", "HBr", "O2", "Мощн. ВЧГ п-д", "Мощн. ВЧГ ИП", "Давление"]

    def get_point(self, int_y_cl2, int_u, int_p, int_w):
        max_j = 10.0

        y_cl2 = int_y_cl2 * (1.0 / (self.MAIN_NUMBER[0] - 1.0)) * (self.Y_cl2[1] - self.Y_cl2[0]) + self.Y_cl2[0]
        j_ar = 0.0
        j_o2 = 0.0
        j_cl2 = round(max_j * 4 * y_cl2) * 0.25
        j_hbr = max_j - j_ar - j_cl2
        w_dc = 10 * round(0.1 * (int_u * (self.W_dc[1] - self.W_dc[0]) * (1.0 / (self.MAIN_NUMBER[1] - 1.0)) + self.W_dc[0]))
        p = int_p * (self.P[1] - self.P[0]) * (1.0 / (self.MAIN_NUMBER[2] - 1.0)) + self.P[0]
        w_ip = 10 * round(0.1 * (int_w * (self.W_ip[1] - self.W_ip[0]) * (1.0 / (self.MAIN_NUMBER[3] - 1.0)) + self.W_ip[0]))
        return j_ar, j_cl2, j_hbr, j_o2, w_dc, w_ip, p

    def create_N_list(self, number_points):
        self.points = []
        self.param_points = []

        unreach_max = True
        unreach_min_borders = True
        max_num_unique = self.MAIN_NUMBER[0] * self.MAIN_NUMBER[1] * self.MAIN_NUMBER[2] + self.MAIN_NUMBER[3] - 1

        n = 0
        for i in range(number_points):
            num1, num2 = 8 + i * 8, 9 + i * 8
            if i == 0:
                curr_point = (0, 0, 0, 0)
                curr_t = 0
            elif i >= 1 and i <= self.MAIN_NUMBER[3]:
                curr_point = (
                int(0.5 * (self.MAIN_NUMBER[0] - 1)), int(0.5 * (self.MAIN_NUMBER[1] - 1)), int(0.5 * (self.MAIN_NUMBER[2] - 1)),
                i - 1)
            elif (i > self.MAIN_NUMBER[3] and i <= self.MAIN_NUMBER[3] + 2 ** 3) and number_points >= 1 + self.MAIN_NUMBER[3] + 2 ** 3:
                if unreach_min_borders:
                    print("Reach minimum borders")
                    unreach_min_borders = False
                unfound = True
                while unfound:
                    curr_point = (np.random.randint(0, 2) * (self.MAIN_NUMBER[0] - 1),
                                  np.random.randint(0, 2) * (self.MAIN_NUMBER[1] - 1),
                                  np.random.randint(0, 2) * (self.MAIN_NUMBER[2] - 1),
                                  int(0.5 * (self.MAIN_NUMBER[3] - 1)))
                    if not (curr_point in self.points):
                        unfound = False
                        n += 1
            else:
                unfound = True
                while unfound:
                    curr_point = (np.random.randint(0, self.MAIN_NUMBER[0]), np.random.randint(0, self.MAIN_NUMBER[1]),
                                  np.random.randint(0, self.MAIN_NUMBER[2]), int(0.5 * (self.MAIN_NUMBER[3] - 1)))
                    if not (curr_point in self.points):
                        unfound = False
                        n += 1
                    elif i > max_num_unique:
                        unfound = False
                        if unreach_max:
                            print("Too much points")
                            unreach_max = False

            self.points.append(curr_point)
            j_ar, j_cl2, j_hbr, j_o2, w_dc, w_ip, p = self.get_point(*curr_point)
            self.param_points.append([j_ar, j_cl2, j_hbr, j_o2, w_dc, w_ip, p])