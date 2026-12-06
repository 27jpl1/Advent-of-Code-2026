file = open("Barcodes", "r")

total = 0

def check(barcode, num):
    part = barcode[:num]
    end = barcode[num:]
    pointer_1 = 0
    pointer_2 = 0
    while pointer_2 < len(end):
        if part[pointer_1] == "?":
            part = part[:pointer_1] + end[pointer_2] + part[pointer_1 + 1:]
        else:
            if part[pointer_1] == end[pointer_2] or end[pointer_2] == "?":
                pass
            else:
                return False
        pointer_1 += 1
        pointer_2 += 1
        if pointer_1 >= len(part):
            pointer_1 = 0
    return True

for line in file.readlines():
    barcode = line.strip()
    num_instructions = 1
    works = False
    while not works:
        works = check(barcode, num_instructions)
        num_instructions += 1
    total += num_instructions - 1
print(total)