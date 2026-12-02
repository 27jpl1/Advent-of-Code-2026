file = open("Program", "r")

distance = 0
waypoints = ["r", "o", "y", "g", "b", "v"]
current_index = 0
for char in file.readline().strip():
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