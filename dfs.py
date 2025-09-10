# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009

class Graph:
    """A class to represent a graph and perform DFS."""
    def __init__(self):
        self.adj = {}  # Adjacency list
        self.color = {}
        self.parent = {}
        self.d_time = {}  # Discovery time
        self.f_time = {}  # Finish time
        self.time = 0

    def add_edge(self, u, v):
        """Adds an undirected edge between u and v."""
        if u not in self.adj:
            self.adj[u] = []
        self.adj[u].append(v)
        if v not in self.adj:
            self.adj[v] = []
        self.adj[v].append(u)

    def dfs(self):
        """
        The main DFS function that initializes the traversal.
        """
        # Ensure all vertices from the graph are in the dictionaries
        for u in self.adj:
            self.color[u] = "WHITE"
            self.parent[u] = None
        self.time = 0

        # Iterate through all vertices to handle disconnected graphs
        for u in sorted(self.adj.keys()):  # Sorting for consistent output
            if self.color[u] == "WHITE":
                self.dfs_visit(u)

    def dfs_visit(self, u):
        """
        The recursive helper function that performs the traversal.
        """
        print(f"Visiting node: {u}")
        self.time += 1
        self.d_time[u] = self.time
        self.color[u] = "GRAY"

        # Sort adjacent vertices for a predictable traversal order
        if u in self.adj:
            for v in sorted(self.adj[u]):
                if self.color[v] == "WHITE":
                    self.parent[v] = u
                    self.dfs_visit(v)

        self.color[u] = "BLACK"
        self.time += 1
        self.f_time[u] = self.time

# Example usage with the graph from the image:
if __name__ == "__main__":
    g = Graph()
    # Adding edges for the graph shown in the image
    g.add_edge('a', 'b')
    g.add_edge('a', 'c')
    g.add_edge('b', 'd')
    g.add_edge('b', 'e')
    g.add_edge('c', 'd')
    g.add_edge('d', 'e')
    g.add_edge('e', 'f')
    g.add_edge('e', 'h')
    g.add_edge('e', 'i')
    g.add_edge('f', 'g')
    g.add_edge('h', 'i')

    print("Starting DFS traversal...")
    g.dfs()

    print("\n--- Traversal Results ---")
    print("Parent array (DFS Tree):", g.parent)
    print("Discovery times:", g.d_time)
    print("Finish times:", g.f_time)