# test mainboard
origin_mainboard = [
    "...#..",
    "......",
    "F...F.",
    "L..7..",
    "......",
    "...#..",
]

def shape_to_num(shape: str) -> int:
    num = 0
    match shape:
        case "F":
            num = 9
        case "7":
            num = 3
        case "J":
            num = 6
        case "L":
            num = 12
        case "-":
            num = 1
        case "|":
            num = 2
        case "#":
            num = 15
        case ".":
            num = 0
    return(num)

wmb = len(origin_mainboard[0]) - 1
hmb = len(origin_mainboard) - 1
mb = list()
for i in range(hmb+1):
    mb.append(list())
    for j in range(wmb+1):
        mb[i].append(shape_to_num(origin_mainboard[i][j]))
        j += j
    i += 1

mb[0][0] = 9
mb[0][wmb] = 3
mb[hmb][wmb] = 6
mb[hmb][0] = 12

for i in range(1, wmb):
    if mb[0][i] == 15 and mb[0][i-1] == 0:
        mb[0][i-1] = 3
    if mb[0][i] == 15 and mb[0][i+1] == 0:
            mb[0][i+1] = 9
    if mb[hmb][i] == 15 and mb[hmb][i-1] == 0:
        mb[hmb][i-1] = 6
    if mb[hmb][i] == 15 and mb[hmb][i+1] == 0:
            mb[hmb][i+1] = 12

for i in range(1, hmb):
    if mb[i][0] == 15 and mb[i-1][0] == 0:
        mb[i-1][0] = 12
    if mb[i][0] == 15 and mb[i+1][0] == 0:
            mb[0][i+1] = 9
    if mb[i][hmb] == 15 and mb[i-1][hmb] == 0:
        mb[i-1][hmb] = 6
    if mb[i][hmb] == 15 and mb[i+1][hmb] == 0:
            mb[i+1][hmb] = 3

for i in range(0, hmb+1):
    for j in range(1, wmb):
        if mb[i][j] == 0:
            if mb[i][j-1] in [9, 12] and mb[i][j+1] in [3, 6]:
                mb[i][j] = 1
        j += j
    i += 1

for i in range(1, hmb):
    for j in range(0, wmb+1):
        if mb[i][j] == 0:
            if mb[i-1][j] in [3, 9] and mb[i+1][j] in [6, 12]:
                mb[i][j] = 2
        j += j
    i += 1

for i in range(hmb+1):
    for j in range(wmb+1):
        print(mb[i][j], end="")
        j += j
    print()
    i += 1
