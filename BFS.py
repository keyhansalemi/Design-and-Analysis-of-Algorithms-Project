# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009

from collections import deque

def bfs(graph, start_node):

    
    # Initialization
    color = {}
    distance = {}
    parent = {}
    queue = deque()
    
    # Initialize all nodes to 'WHITE', distance to infinity, and parent to None
    for node in graph:
        color[node] = "WHITE"
        distance[node] = float('inf')
        parent[node] = None

    # Set up the starting node
    color[start_node] = "GRAY"  # Use GRAY to indicate a node is in the queue
    distance[start_node] = 0
    queue.append(start_node)

    while queue:
        u = queue.popleft()
        
        # Explore neighbors
        if u in graph:
            for v in graph[u]:
                if color[v] == "WHITE":
                    color[v] = "GRAY"
                    distance[v] = distance[u] + 1
                    parent[v] = u
                    queue.append(v)
        
        color[u] = "BLACK" # Mark as completely explored

    return parent, distance

# Example Usage:
if __name__ == "__main__":
    # Define a sample graph using an adjacency list
    my_graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'D'],
        'D': ['E', 'D'],
        'E': ['I', 'F', 'H', 'B'],
        'F': ['G'],
        'G': ['F'],
        'H': ['I', 'E'],
        'I': ['H'],
    }

    start = 'A'
    parents, distances = bfs(my_graph, start)
    
    print(f"BFS traversal starting from node '{start}':")
    print("Parent Dictionary (BFS tree):", parents)
    print("Distance from start node:", distances)
