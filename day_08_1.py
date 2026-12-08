seed = "qkftmdcw"
start = 1485 + 100000000000000
length = 16

# exemple
# seed = "abcde"
# start = 60 #+ 100000000000000
# length = 8

password = list([c for c in seed])
pos = 0
n = 1
l = len(password)
while (pos+len(password)) < (start+length):
# while len(password) < (start + length):
# while l < (start + length):
    pos += 1
    for i in range(pos-1, -1, -1):
        password.append(password[i])
    password.pop(0)
#     # str_copied = password[n-1:n+n-1]
#     # for i in range(len(str_copied), 0, -1):
#     #     password += str_copied[i - 1]
#     l += n
#     # print(f"{l:15}")
#     n += 1
# print(n)
# print(password[start-1:start+length-1])
# print(pos)
# for c in password:
#     print(c, end="")
# print()
word = ""
for i in range(start-pos-1, start-pos+length-1):
    word += password[i]
print(word)