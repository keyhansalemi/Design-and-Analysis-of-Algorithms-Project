# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009

class Graph:

    def __init__(self, vertices):
        self.vertices = vertices
        self.edges = []

    def add_edge(self, u, v, w):
        #directed edge from u to v with weight w
        self.edges.append([u, v, w])

    def bellman_ford(self, src):
        #  Initialize distances
        dist = {vertex: float('inf') for vertex in self.vertices}
        dist[src] = 0

        # Relax all edges |V| - 1 times
        for _ in range(len(self.vertices) - 1):
            for u, v, w in self.edges:
                if dist[u] != float('inf') and dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w

        #  Check for negative-weight cycles
        for u, v, w in self.edges:
            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                print("Graph contains a negative weight cycle.")
                return False

        return dist

# Example
if __name__ == "__main__":
    
    
    vertex_names = ['s', 't', 'x', 'y', 'z']
    
    g = Graph(vertex_names)
    
    # Add the edges with their weights
    g.add_edge('s', 't', 6)
    g.add_edge('s', 'y', 7)
    g.add_edge('t', 'x', 5)
    g.add_edge('t', 'y', 8)
    g.add_edge('t', 'z', -4)
    g.add_edge('x', 't', -2)
    g.add_edge('y', 'x', -3)
    g.add_edge('y', 'z', 9)
    g.add_edge('z', 's', 2)
    g.add_edge('z', 'x', 7)

    source_vertex = 's'
    shortest_distances = g.bellman_ford(source_vertex)

    if shortest_distances:
        print(f"Shortest distances from source vertex '{source_vertex}':")
        for vertex, distance in shortest_distances.items():
            print(f"Vertex {vertex}: {distance}")