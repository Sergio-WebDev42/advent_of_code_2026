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

# for b in number.buttons:
#     number.num = "0"
#     number.num = b()
#     print(number.num)
#     nb_comb.add(int(number.num))

# for b1 in number.buttons:
#     for b2 in number.buttons:
#         number.num = "0"
#         number.num = b1()
#         number.num = b2()
#         print(number.num)
#         nb_comb.add(int(number.num))

# for b1 in number.buttons:
#     for b2 in number.buttons:
#         for b3 in number.buttons:
#             number.num = "0"
#             number.num = b1()
#             number.num = b2()
#             number.num = b3()
#             print(number.num)
#             nb_comb.add(int(number.num))

def push_button(nb_b: int) -> None:
    nb_b -= 1
    init_num = number.num
    for b in number.buttons:
        number.num = init_num
        n = b()
        if len(n) <= 4:
            number.num = n
            # print(number.num)
            nb_comb.add(int(number.num))
        if nb_b != 0:
            push_button(nb_b)
    return()

for nb_button in range(10):
    print("Nombre de boutons : ", nb_button, "   =>   ", sum(nb_comb))
    number.num = "0"
    push_button(nb_button+1)

print(nb_comb)
print(sum(nb_comb))
