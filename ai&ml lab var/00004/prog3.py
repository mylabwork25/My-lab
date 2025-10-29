def dls(graph, start, goal, depth):

    if depth == 0 and start == goal:
        return [start]
    if depth > 0:
        for neighbor in graph.get(start, []):
            print("visiting:",depth,neighbor)
            path = dls(graph, neighbor, goal, depth - 1)
           
            if path:
                return [start] + path
    return None

def iddfs(graph, start, goal, max_depth):

    for depth in range(max_depth + 1):
        print("at depth :",depth)
        path = dls(graph, start, goal, depth)
        if path:

            return path
    return None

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
    
start_node = 'A'
goal_node = 'H'
max_depth_limit = 4
    
result = iddfs(graph, start_node, goal_node, max_depth_limit)
    
if result:
        print("Path found:", result)
else:
        print("No path found within depth limit.")