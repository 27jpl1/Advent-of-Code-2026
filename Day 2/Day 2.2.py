file = open("Program", "r")

hist = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}

for char in file.readline().strip():
    hist[char] += 1

rearranged = ("r" * hist["r"]) + ("v" * hist["v"]) + ("b" * hist["b"]) + ("g" * hist["g"]) + ("y" * hist["y"]) + ("o" * hist["o"])

distance = 0
waypoints = ["r", "o", "y", "g", "b", "v"]
current_index = 0
for char in rearranged:
    next_index = waypoints.index(char)
    dist_between = next_index - current_index
    if dist_between > 0:
        distance += dist_between
    if dist_between == 0:
        distance += 6
    if dist_between < 0:
        distance += (6 + dist_between)
    current_index = next_index
print(distance)