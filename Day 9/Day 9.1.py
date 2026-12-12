from scipy.stats import nchypergeom_wallenius

file = open("Mainboard", "r")

grid = []

for line in file.readlines():
    row = []
    for char in line.strip():
        row.append(char)
    grid.append(row)

def check(pos):
    row = pos[0]
    col = pos[1]
    if row - 1 < 0 or grid[row - 1][col] in ["-", "L", "J", "#"]:
        can_go_up = False
    else:
        can_go_up = True

    if row + 1 >= len(grid) or grid[row + 1][col] in ["-", "F", "7", "#"]:
        can_go_down = False
    else:
        can_go_down = True

    if col - 1 < 0 or grid[row][col - 1] in ["|", "7", "J", "#"]:
        can_go_left = False
    else:
        can_go_left = True

    if col + 1 >= len(grid[row]) or grid[row][col + 1] in ["|", "F", "L", "#"]:
        can_go_right = False
    else:
        can_go_right = True

    if can_go_up and can_go_left and not can_go_down and not can_go_right:
        return "J"
    elif can_go_up and can_go_right and not can_go_down and not can_go_left:
        return "L"
    elif can_go_up and can_go_down and not can_go_left and not can_go_right:
        return "|"
    elif can_go_down and can_go_left and not can_go_up and not can_go_right:
        return "7"
    elif can_go_down and can_go_right and not can_go_up and not can_go_left:
        return "F"
    elif can_go_left and can_go_right and not can_go_up and not can_go_down:
        return "-"
    else:
        #top and left force J
        if row - 1 >= 0 and col - 1 >= 0 and grid[row - 1][col] in ["|", "7", "F"] and grid[row][col - 1] in ["-", "L", "F"]:
            return "J"
        #top and right force L
        elif row - 1 >= 0 and col + 1 < len(grid[row]) and grid[row - 1][col] in ["|", "7", "F"] and grid[row][col + 1] in ["-", "J", "7"]:
            return "L"
        #bottom and left force 7
        elif row + 1 < len(grid) and col - 1 >= 0 and grid[row + 1][col] in ["|", "J", "L"] and grid[row][col - 1] in ["-", "L", "F"]:
            return "7"
        #bottom and right for F
        elif row + 1 < len(grid) and col + 1 < len(grid[row]) and grid[row + 1][col] in ["|", "J", "L"] and grid[row][col + 1] in ["-", "J", "7"]:
            return "F"
        # left and right force -
        elif col - 1 >= 0 and col + 1 < len(grid[row]) and grid[row][col - 1] in ["-", "L", "F"] and grid[row][col + 1] in ["-", "J", "7"]:
            return "-"
        #top and bottom force |
        elif row - 1 >= 0 and row + 1 < len(grid) and grid[row - 1][col] in ["|", "7", "F"] and grid[row + 1][col] in ["|", "J", "L"]:
            return "|"
        else:
            return "."

dots = []
for i, row in enumerate(grid):
    for j, col in enumerate(grid[i]):
        if grid[i][j] == ".":
            dots.append((i,j))

not_equal = True
while not_equal:
    new_dots = []
    for dot in dots:
        piece = check(dot)
        if piece == ".":
            new_dots.append(dot)
        else:
            grid[dot[0]][dot[1]] = piece

    if len(dots) == len(new_dots):
        not_equal = False
    dots = new_dots

row = 0
col = 0
total = 0
time =  {"#": 0, ".": 0, "|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
while row < len(grid):
    col = 0
    while col < len(grid[row]):
        piece = grid[row][col]
        total += time[piece] * (1 + row + (1000 * col))
        col += 1
    row += 1

print(total)
