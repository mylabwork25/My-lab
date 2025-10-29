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

def iddfs(graph, start, goal, max_depth):
    for depth in range(max_depth + 1):
        result = dls(graph, start, goal, depth)
        if result != "cutoff" and result != "failure":
            return result
    return None

start_node = 'A'
goal_node = 'I'
max_depth_limit = 5

result = iddfs(graph, start_node, goal_node, max_depth_limit)

if result is None:
    print("No path found within the depth limit.")
else:
    print("Path to goal:", result)
