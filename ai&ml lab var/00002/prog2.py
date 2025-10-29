
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': ['H'],
    'E': ['I','J'],
    'F': ['K'],
    'G': ['L','M'],
    'H': ['N'],
    'I': [],
    'J': [],
    'K': [],
    'L': [],
    'M': [],
    'N': [],
}

def dls(graph, current, goal, limit, path=None, visited=None):
    if path is None:
        path = []
    if visited is None:
        visited = set()

    path.append(current)
    visited.add(current)

    if current == goal:
        return path

    if limit <= 0:
        return "cutoff"

    for neighbor in graph.get(current, []):
        if neighbor not in visited:
            result = dls(graph, neighbor, goal, limit - 1, path.copy(), visited.copy())
            if result != "cutoff" and result != "failure":
                return result

    return "failure"

start_node = 'A'
goal_node = 'I'
depth_limit =4

result = dls(graph, start_node, goal_node, depth_limit)

if result == "cutoff":
    print("Search stopped due to depth limit.")
elif result == "failure":
    print("No path found within the depth limit.")
else:
    print("Path to goal:", result)