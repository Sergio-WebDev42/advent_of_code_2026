seed = "qkftmdcw"
start = 1485
length = 16

# # exemple
# seed = "abcde"
# start = 60
# length = 8

password = seed

n = 1
while len(password) < (start + length):
    str_copied = password[n-1:n+n-1]
    for i in range(len(str_copied), 0, -1):
        password += str_copied[i - 1]
    n += 1
print(password[start-1:start+length-1])
