from collections import deque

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

def bfs(start, goal):
    visited = set()
    queue = deque([(start, [start])])
    nodes_generated = 0
    order = []

    while queue:
        node, path = queue.popleft()
        nodes_generated += 1
        order.append(node)

        if node == goal:
            print("BFS visiting order:", " -> ".join(order))
            print(f"BFS: Found goal {goal} after generating {nodes_generated} nodes.")
            print(f"Path: {' -> '.join(path)}")
            return

        if node not in visited:
            visited.add(node)
            for neighbor in graph[node]:
                queue.append((neighbor, path + [neighbor]))
    print("BFS visiting order:", " -> ".join(order))
    print("BFS: Goal not found.")

def dfs(start, goal):
    visited = set()
    stack = [(start, [start])]
    nodes_generated = 0
    order = []

    while stack:
        node, path = stack.pop()
        nodes_generated += 1
        order.append(node)

        if node == goal:
            print("DFS visiting order:", " -> ".join(order))
            print(f"DFS: Found goal {goal} after generating {nodes_generated} nodes.")
            print(f"Path: {' -> '.join(path)}")
            return

        if node not in visited:
            visited.add(node)
            for neighbor in reversed(graph[node]):
                stack.append((neighbor, path + [neighbor]))

    print("DFS: Goal not found.")
    print("DFS visiting order:", " -> ".join(order))


start_node = 'A'
goal_node = 'L'

print("=== BFS ===")
bfs(start_node, goal_node)

print("\n=== DFS ===")
dfs(start_node, goal_node)