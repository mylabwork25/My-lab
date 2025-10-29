# Depth-Limited Search Algorithm in Python

# Sample graph using adjacency list
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

def depth_limited_search(graph, current, goal, limit, path=None, visited=None):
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
            result = depth_limited_search(graph, neighbor, goal, limit - 1, path.copy(), visited.copy())
            if result != "cutoff" and result != "failure":
                return result

    return "failure"

# Example usage
start_node = 'A'
goal_node = 'F'
depth_limit = 3

result = depth_limited_search(graph, start_node, goal_node, depth_limit)

if result == "cutoff":
    print("Search stopped due to depth limit.")
elif result == "failure":
    print("No path found within the depth limit.")
else:
    print("Path to goal:", result)