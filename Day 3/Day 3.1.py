file = open("Trees", "r")

grid = []

for line in file.readlines():
    row = []
    for char in line.strip():
        row.append(char)
    grid.append(row)

squares = 0
for r in range(0, len(grid)):
    for c in range(0, len(grid[0])):
        if grid[r][c] == "#":
            dist = 1
            while (r + dist) < len(grid) and (c + dist) < len(grid[0]):
                if grid[r][c + dist] == "#" and grid[r + dist][c] == "#" and grid[r + dist][c + dist] == "#":
                    squares += 1
                dist += 1

print(squares)