file = open("Instruction Manual", "r")

all_connections = {}

for line in file.readlines():
    line = line.strip().split("-")
    main = line[0]
    connections = line[1].split(",")
    for connection in connections:
        if main in all_connections.keys():
            all_connections[main].append(connection)
        else:
            all_connections[main] = [connection]
        if connection in all_connections.keys():
            all_connections[connection].append(main)
        else:
            all_connections[connection] = [main]

corners = []
visited = set()

for connection in all_connections:
    if len(all_connections[connection]) == 2:
        corners.append(connection)
        visited.add(connection)

def run_bfs_once(lst, visits):
    new_queue = []
    for spot in lst:
        for con in all_connections[spot]:
            if con not in visited:
                new_queue.append(con)
                visits.add(con)
    return new_queue, visits

queue = corners
i = 0
while len(queue) > 1:
    queue, visited = run_bfs_once(queue, visited)
    i += 1

print(queue[0])

