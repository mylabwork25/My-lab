from collections import deque

def bidirectional_search(graph, start, goal):
    if start == goal:
        return [start]

    forward_queue = deque([start])
    backward_queue = deque([goal])

    forward_visited = {start}
    backward_visited = {goal}

    forward_parent = {start: None}
    backward_parent = {goal: None}

    while forward_queue and backward_queue:
        current_forward = forward_queue.popleft()
        for neighbor in graph.get(current_forward, []):
            if neighbor not in forward_visited:
                forward_visited.add(neighbor)
                forward_parent[neighbor] = current_forward
                forward_queue.append(neighbor)

                if neighbor in backward_visited:
                    return reconstruct_path(neighbor, forward_parent, backward_parent)


        current_backward = backward_queue.popleft()
        for neighbor in graph.get(current_backward, []):
            if neighbor not in backward_visited:
                backward_visited.add(neighbor)
                backward_parent[neighbor] = current_backward
                backward_queue.append(neighbor)

                if neighbor in forward_visited:
                    return reconstruct_path(neighbor, forward_parent, backward_parent)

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
    print("Enter the number of edges in the graph:")
    edges_count = int(input())
    graph = {}

    print("Enter edges in the format 'node1 node2' (without quotes), one per line:")
    for _ in range(edges_count):
        u, v = input().strip().split()
        graph.setdefault(u, []).append(v)
        graph.setdefault(v, []).append(u)

    print("Enter start node:")
    start = input().strip()
    print("Enter goal node:")
    goal = input().strip()

    path = bidirectional_search(graph, start, goal)
    if path:
        print("Path found:", " -> ".join(path))
    else:
        print("No path found between", start, "and", goal)

if __name__ == "__main__":
    main()
