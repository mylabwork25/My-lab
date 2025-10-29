from collections import deque

# Graph definition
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


def dls(start, goal, limit):
    visited = set()
    stack = [(start, [start], 0)]
    nodes_count = 0
    order = []

    while stack:
        node, path, depth = stack.pop()
        nodes_count += 1
        order.append(node)

        if node == goal:
            print("DLS visiting order:", " -> ".join(order))
            print(f"DLS: Found goal {goal} after generating {nodes_count} nodes.")
            print(f"Path: {' -> '.join(path)}")
            return

        if node not in visited:
            visited.add(node)
            if depth < limit:
                for neighbor in reversed(graph[node]):
                    stack.append((neighbor, path + [neighbor], depth + 1))

    print("DLS: Goal not found within depth limit.")
    print("DLS visiting order:", " -> ".join(order))



start_node = 'A'
goal_node = 'L'
depth_limit = 2

print("\n=== Depth-Limited Search (DLS) ===")
dls(start_node, goal_node, depth_limit)
