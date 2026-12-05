file = open("Trees", "r")

trees = []
squares = 0

#given two tuples of two items
def manhattan_dist(a,b):
    r1, c1 = a
    r2, c2 = b
    return abs(r1 - r2) + abs(c1 - c2)

for i, line in enumerate(file.readlines()):
    for j, char in enumerate(line.strip()):
        if char == "#":
            trees.append((i,j))

start = 0
while start < (len(trees) - 3):
    second = start + 1
    third = start + 2
    fourth = start + 3
    while second < (len(trees) - 2):
        third = second + 1
        fourth = second + 2
        while third < (len(trees) - 1):
            fourth = third + 1
            while fourth < len(trees):
                first = trees[start]
                not_first = [trees[second], trees[third], trees[fourth]]
                furthest_dist = 0
                furthest = (0,0)
                for tree in not_first:
                    mdist = manhattan_dist(first, tree)
                    if mdist > furthest_dist:
                        furthest_dist = mdist
                        furthest = tree
                not_first.remove(furthest)
                if manhattan_dist(first, not_first[0]) == manhattan_dist(first, not_first[1]) == manhattan_dist(furthest, not_first[0]) == manhattan_dist(furthest, not_first[1]):
                    if manhattan_dist(first, furthest) == manhattan_dist(not_first[0], not_first[1]):
                        squares += 1
                fourth += 1
            third += 1
        second += 1
    start += 1

print(squares)
#This took almost 48 hours to run...