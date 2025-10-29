def bidirectional_search(graph, start, goal):
    if start == goal:
        return [start]

    front_queue = [start]
    back_queue = [goal]

    front_visited = {start}
    back_visited = {goal}

    while front_queue and back_queue:
        front_node = front_queue.pop(0)
        if front_node in back_visited:
            print("path found meeting at node:", front_node)
            return True
        
        for neighbor in graph.get(front_node, []):
            if neighbor not in front_visited:
                front_visited.add(neighbor)
                front_queue.append(neighbor)

        back_node = back_queue.pop(0)
        if back_node in front_visited:
            print("path found meeting at node:", back_node)
            return True
                
        for neighbor in graph.get(back_node, []):
            if neighbor not in back_visited:
                back_visited.add(neighbor)
                back_queue.append(neighbor)

    print("No path found")
    return False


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
    n = int(input("Enter number of nodes:"))
    for i in range(n):
        node = input(f"enter node{i+1} name:")
        neighbor = input(f"enter neighbors of {node} (space required) :").split()
        graph[node] = neighbor
    start = input("enter a start node:")
    goal = input("enter goal node :")
    bidirectional_search(graph, start, goal)

if __name__ == "__main__":
    main()
   