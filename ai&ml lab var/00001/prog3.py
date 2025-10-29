graph = {
  'A' : ['B','C'],
  'B' : ['D', 'F'],
  'C' : ['G'],
  'D' : [],
  'F' : ['H'],
  'G' : [],
  'H' : []
}

def dfs_recursive(graph, node, visited=None):
    if visited is None:
        visited = set() 
    visited.add(node)
    print(node)
    for child in graph[node]:
        if child not in visited:
            dfs_recursive(graph, child, visited)

dfs_recursive(graph, 'A')