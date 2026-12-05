# [9] [0->2] [1->9] [*7] [bksp] [/2] [*8] [4] [oct]

class Mw():

    def __init__(self):
        self.num: str = "0"
        self.buttons: list[callable] = [
            self.button_4,
            self.button_9,
            self.button_0_2,
            self.button_1_9,
            self.button_mul_7,
            self.button_mul_8,
            self.button_div_2,
            self.button_bksp,
            self.button_oct
        ]

    def button_4(self) -> str:
        if self.num == "0":
            num = "4"
        else:
            num = self.num + "4"
        return(num)

    def button_9(self) -> str:
        if self.num == "0":
            num = "9"
        else:
            num = self.num + "9"
        return(num)

    def button_0_2(self) -> str:
        new_num: str = ""
        for c in self.num:
            if c == "0":
                new_num += "2"
            else:
                new_num += c
        num = new_num
        return(num)

    def button_1_9(self) -> str:
        new_num: str = ""
        for c in self.num:
            if c == "1":
                new_num += "9"
            else:
                new_num += c
        num = new_num
        return(num)

    def button_mul_7(self) -> str:
        num = str(int(self.num) * 7)
        return(num)

    def button_mul_8(self) -> str:
        num = str(int(self.num) * 8)
        return(num)

    def button_div_2(self) -> str:
        num = str(int(self.num) // 2)
        return(num)

    def button_bksp(self) -> str:
        if len(self.num) == 1:
            num = "0"
        else:
            num = self.num[0:len(self.num) - 1]
        return(num)

    def button_oct(self) -> str:
        num = f"{int(self.num):o}"
        return(num)


nb_comb = set([0])
number = Mw()
new_num = set([0])
while len(new_num) > 0:
    num = new_num.pop()
    for b in number.buttons:
        number.num = str(num)
        number.num = b()
        if len(number.num) <= 4 and int(number.num) not in nb_comb:
            nb_comb.add(int(number.num))
            new_num.add(int(number.num))

# print(nb_comb)
print(sum(nb_comb))
