file = open("Password", "r")

password = file.readline().strip().split()[1]
start = int(file.readline().strip().split()[2])
length = int(file.readline().strip().split()[2])

i = 1
while len(password) < (start + length):
    part = password[i - 1: i + i - 1]
    password += part[::-1]
    i += 1

print(password[start - 1: start + length - 1])