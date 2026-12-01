file = open("IDs", "r")

dic = {}
for line in file.readlines():
    num = int(line)
    if num in dic.keys():
        dic[num] += 1
    else:
        dic[num] = 1

#first value is the id, second is the number of appearances
#7 is highest num of appearances
high = (0, 8)
middle = (0,8)
low = (0,8)

for key in dic.keys():
    num_appearance = dic[key]
    if num_appearance <= high[1]:
        low = middle
        middle = high
        high = (key, num_appearance)
    elif num_appearance <= middle[1]:
        low = middle
        middle = (key, num_appearance)
    elif num_appearance <= low[1]:
        low = (key, num_appearance)

print(high[0] * middle[0] * low[0])
