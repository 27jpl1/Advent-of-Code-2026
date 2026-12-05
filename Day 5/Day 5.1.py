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

def use_buttons(val, buttons):
    for button in buttons:
        val = use_button(val, button)
    return val

possible_numbers = set()
for button_1 in buttons:
    for button_2 in buttons:
        for button_3 in buttons:
            found =  use_buttons(0, [button_1, button_2, button_3])
            print(found, [button_1, button_2, button_3])
            possible_numbers.add(found)

total = 0
for num in possible_numbers:
    total += num
print(total)
