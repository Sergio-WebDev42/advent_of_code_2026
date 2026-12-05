# [9] [0->2] [1->9] [*7] [bksp] [/2] [*8] [4] [oct]

class Mw():

    def __init__(self):
        self.num: str = "0"
        self.inv_buttons: list[callable] = [
            self.inv_button_4,
            self.inv_button_9,
            self.inv_button_2_0,
            self.inv_button_9_1,
            self.inv_button_mul_7,
            self.inv_button_mul_8,
            self.inv_button_div_2,
            # self.inv_button_oct,
            # self.inv_button_bksp,
        ]

    def inv_button_4(self) -> bool:
        if self.num[-1] == "4":
            if len(self.num) == 1:
                self.num = "0"
            else:
                self.num = self.num[0:len(self.num) - 1]
            return(True)
        else:
            return(False)

    def inv_button_9(self) -> str:
        if self.num[-1] == "9":
            if len(self.num) == 1:
                self.num = "0"
            else:
                self.num = self.num[0:len(self.num) - 1]
            return(True)
        else:
            return(False)

    def inv_button_2_0(self) -> bool:
        find: bool = False
        new_num: str = ""
        for c in self.num:
            if c == "2":
                new_num += "0"
                find = True
            else:
                new_num += c
        self.num = new_num
        return(find)

    def inv_button_9_1(self) -> bool:
        find: bool = False
        new_num: str = ""
        for c in self.num:
            if c == "9":
                new_num += "1"
                find = True
            else:
                new_num += c
        self.num = new_num
        return(find)

    def inv_button_mul_7(self) -> bool:
        if (int(self.num) % 7) == 0:
            self.num = str(int(self.num) // 7)
            return(True)
        else:
            return(False)

    def inv_button_mul_8(self) -> bool:
        if int(self.num) % 8 == 0:
            self.num = str(int(self.num) // 8)
            return(True)
        else:
            return(False)

    def inv_button_div_2(self) -> bool:
        if int(self.num) * 2 <= 9999:
            self.num = str(int(self.num) * 2)
            return(True)
        else:
            return(False)

    # def inv_button_bksp(self) -> str:
    #     if len(self.num) == 1:
    #         num = "0"
    #     else:
    #         num = self.num[0:len(self.num) - 1]
    #     return(num)

    # def inv_button_oct(self) -> bool:
    #     self.num = f"{int("0o" + self.num)}"
    #     return(True)


nb_comb = set([0])
number = Mw()

def inv_button() -> bool:
    print(number.num)
    if number.num == "0":
        return(True)
    for ib in number.inv_buttons:
        if ib():
            if number.num in num_visited:
                continue
            num_visited.add(number.num)
            if number.num in nb_comb:
                return(True)
            if inv_button():
                return(True)
    return(False)

for num in range(10000):
    num_ok = True
    number.num = str(num)
    # while num_ok and number.num != "0":
    #     num_ok = inv_button()
    num_visited = set()
    if inv_button():
        nb_comb.add(num)


print(nb_comb)
print(sum(nb_comb))
