import queue

file = open("Buttons", "r")

buttons = file.readline().strip().split()

#assumes each number is a digit
def use_button(val, button):
    if button == "[bksp]":
        return val // 10
    elif button == "[oct]":
        return int(oct(val)[2:])
    elif "->" in button:
        return int(str(val).replace(button[1], button[4]))
    elif button[1] == "/":
        return val // int(button[2])
    elif button[1] == "*":
        return val * int(button[2])
    else:
        return int(str(val) + button[1])

made_numbers = set()
queue = [0]

while queue:
    val = queue.pop()
    for button in buttons:
        new_val = use_button(val, button)
        if new_val not in made_numbers and new_val <= 9999:
            made_numbers.add(new_val)
            queue.append(new_val)

total = 0
for num in made_numbers:
    total += num
print(total)
