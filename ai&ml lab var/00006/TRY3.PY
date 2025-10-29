from collections import deque

def bidirectional_search(graph, start, goal):
    if start == goal:
        return [start]

    front_queue = deque([start])
    back_queue = deque([goal])

    front_visited = {start}
    back_visited = {goal}

    front_parent = {start: None}
    back_parent = {goal: None}

    while front_queue and back_queue:
        front_node = front_queue.popleft()
        if front_node in back_visited:
            return reconstruct_path(front_node, front_parent, back_parent)

        for neighbor in graph.get(front_node, []):
            if neighbor not in front_visited:
                front_visited.add(neighbor)
                front_parent[neighbor] = front_node
                front_queue.append(neighbor)

        back_node = back_queue.popleft()
        if back_node in front_visited:
            return reconstruct_path(back_node, front_parent, back_parent)

        for neighbor in graph.get(back_node, []):
            if neighbor not in back_visited:
                back_visited.add(neighbor)
                back_parent[neighbor] = back_node
                back_queue.append(neighbor)

    print("No path found")
    return None

def reconstruct_path(meeting_node, forward_parent, backward_parent):
    path_forward = []
    node = meeting_node
    while node is not None:
        path_forward.append(node)
        node = forward_parent[node]
    path_forward.reverse()

    path_backward = []
    node = backward_parent[meeting_node]
    while node is not None:
        path_backward.append(node)
        node = backward_parent[node]

    return path_forward + path_backward

def main():
    graph = {}
    n = int(input("Enter number of nodes: "))
    for i in range(n):
        node = input(f"Enter node {i+1} name: ")
        neighbors = input(f"Enter neighbors of {node} (space separated): ").split()
        graph[node] = neighbors

    start = input("Enter start node: ")
    goal = input("Enter goal node: ")

    path = bidirectional_search(graph, start, goal)
    if path:
        print("Path found:", " -> ".join(path))
    else:
        print("No path found")

if __name__ == "__main__":
    main()
