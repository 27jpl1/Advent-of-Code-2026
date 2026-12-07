file = open("Locations", "r")

descriptions = {}

for line in file.readlines():
    description = line.strip().split()
    descriptions[description[0]] = description[1:]

locations = {}

def find_location(string):
    if string in locations.keys():
        return locations[string]

    description = descriptions[string]
    if description[1] == "at":
        x, y = description[2].split(",")
        locations[string] = [int(x), int(y)]
        return [int(x),int(y)]

    elif description[1] == "between":
        first_loc = find_location(description[2])
        second_loc = find_location(description[4])
        new_x = (first_loc[0] + second_loc[0]) // 2
        new_y = (first_loc[1] + second_loc[1]) // 2
        locations[string] = [new_x, new_y]
        return [new_x, new_y]

    else:
        point = find_location(description[3])
        move_x, move_y = description[1].split(",")
        if move_x[0] == "+":
            move_x = int(move_x[1:])
        else:
            move_x = int(move_x)
        if move_y[0] == "+":
            move_y = int(move_y[1:])
        else:
            move_y = int(move_y)
        locations[string] = [point[0] + move_x, point[1] + move_y]
        return [point[0] + move_x, point[1] + move_y]


print(find_location("SHOVEL"))