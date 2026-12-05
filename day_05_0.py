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

    def button_4(self) -> None:
        if self.num == "0":
            self.num = "4"
        else:
            self.num += "4"

    def button_9(self) -> None:
        if self.num == "0":
            self.num = "9"
        else:
            self.num += "9"

    def button_0_2(self) -> None:
        new_num: str = ""
        for c in self.num:
            if c == "0":
                new_num += "2"
            else:
                new_num += c
        self.num = new_num

    def button_1_9(self) -> None:
        new_num: str = ""
        for c in self.num:
            if c == "1":
                new_num += "9"
            else:
                new_num += c
        self.num = new_num

    def button_mul_7(self) -> None:
        self.num = str(int(self.num) * 7)

    def button_mul_8(self) -> None:
        self.num = str(int(self.num) * 8)

    def button_div_2(self) -> None:
        self.num = str(int(self.num) // 2)

    def button_bksp(self) -> None:
        if len(self.num) == 1:
            self.num = "0"
        else:
            self.num = self.num[0:len(self.num) - 1]

    def button_oct(self) -> None:
        self.num = f"{int(self.num):o}"


nb_comb = set([0])
number = Mw()

for b in number.buttons:
    number.num = "0"
    b()
    print(number.num)
    nb_comb.add(int(number.num))

for b1 in number.buttons:
    for b2 in number.buttons:
        number.num = "0"
        b1()
        b2()
        print(number.num)
        nb_comb.add(int(number.num))

for b1 in number.buttons:
    for b2 in number.buttons:
        for b3 in number.buttons:
            number.num = "0"
            b1()
            b2()
            b3()
            print(number.num)
            nb_comb.add(int(number.num))

print(nb_comb)
print(sum(nb_comb))
