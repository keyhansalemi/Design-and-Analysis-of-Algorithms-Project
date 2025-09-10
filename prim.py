# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009
import heapq

def prims_algorithm(graph, start_node):

    # Corresponds to: for (each u ∈ V) {key[u]=∞; π[u]=NIL}
    # key[u] stores the minimum weight of an edge connecting u to the MST.
    # parent[u] stores the parent of u in the MST.
    key = {node: float('inf') for node in graph}
    parent = {node: None for node in graph}

    # A set to efficiently check which vertices have been added to the MST.
    in_mst = set()

    # Corresponds to: key[r]=0
    # Set the key for the starting node to 0 so it's picked first.
    key[start_node] = 0

    # Corresponds to: Q = V
    # The priority queue 'Q' stores tuples of (key, node).
    # We initialize it with the start node.
    priority_queue = [(0, start_node)]

    # Corresponds to: while (Q ≠ φ)
    while priority_queue:
        # Corresponds to: u = EXTRACT-MIN(Q)
        # Get the vertex 'u' with the smallest key that's not yet in the MST.
        current_key, u = heapq.heappop(priority_queue)

        # If we have already finalized this node, skip it.
        # This handles outdated entries in the priority queue.
        if u in in_mst:
            continue

        in_mst.add(u)

        # Corresponds to: for (each v ∈ Adj[u])
        # Iterate over all adjacent vertices 'v' of 'u'.
        if u in graph:
            for v, weight in graph[u].items():
                # Corresponds to: if (v ∈ Q and w(u, v) < key[v])
                # The condition `v not in in_mst` is equivalent to `v ∈ Q`.
                if v not in in_mst and weight < key[v]:
                    # Corresponds to: {π[v]=u; key[v]=w(u,v)}
                    # Update the parent and key of 'v'.
                    parent[v] = u
                    key[v] = weight
                    # Add the updated entry to the priority queue. This may create
                    # duplicates, which are handled by the `if u in in_mst` check.
                    heapq.heappush(priority_queue, (key[v], v))

    # Calculate the total weight of the MST
    total_weight = sum(key.values())

    return parent, total_weight


if __name__ == '__main__':
    # Define a graph using an adjacency list format
    example_graph = {
        'A': {'B': 10, 'C': 12},
        'B': {'A': 10, 'C': 9, 'D': 8},
        'C': {'A': 12, 'E': 3, 'D':9, 'F':1},
        'D': {'B': 8, 'E': 7, 'H':5, 'G':8},
        'E': {'C': 3, 'D': 7, 'F':3},
        'F': {'C': 1, 'E': 3, 'H':6},
        'H': {'F': 6, 'D': 5, 'G':9, 'I':11},
        'I': {'G': 2, 'H': 11},
        'G': {'D': 8, 'H': 9, 'I':2},
    }
    #
    start_vertex = 'A'
    mst_parent_map, mst_weight = prims_algorithm(example_graph, start_vertex)

    print(f"Prim's Algorithm starting from vertex '{start_vertex}':")
    print("------------------------------------------")
    print("Edges in the Minimum Spanning Tree:")

    for node, parent_node in mst_parent_map.items():
        if parent_node is not None:
            # Look up the weight from the original graph definition
            weight = example_graph[node][parent_node]
            print(f"  Edge: {parent_node} -- {node},  Weight: {weight}")

    print("------------------------------------------")
    print(f"Total weight of the MST: {mst_weight}")