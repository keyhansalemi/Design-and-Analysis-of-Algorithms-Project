# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009

from typing import List, Tuple, Hashable, Dict

# -------- Disjoint Set Union (Union-Find) --------
class DSU:
    def __init__(self, items: List[Hashable]):
        self.parent: Dict[Hashable, Hashable] = {x: x for x in items}
        self.rank: Dict[Hashable, int] = {x: 0 for x in items}

    def find(self, x: Hashable) -> Hashable:
        # path compression
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a: Hashable, b: Hashable) -> bool:
        # union by rank; returns True if merged (i.e., no cycle)
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True


# -------- Kruskal's algorithm --------
Edge = Tuple[Hashable, Hashable, float]  # (u, v, weight)

def kruskal_mst(edges: List[Edge]) -> Tuple[float, List[Edge]]:
    """
    Compute a Minimum Spanning Tree using Kruskal's algorithm.

    Parameters
    ----------
    edges : list of (u, v, w)
        Undirected weighted edges. u and v can be any hashable labels.

    Returns
    -------
    total_weight : float
        Sum of weights of the MST edges.
    mst_edges : list of edges
        The edges selected in the MST (size = |V|-1 if the graph is connected).

    Notes
    -----
    - Time complexity: O(E log E) for sorting + near-linear for DSU.
    - If the graph is disconnected, this returns a Minimum Spanning Forest.
    """
    # collect all vertices
    vertices = set()
    for u, v, _ in edges:
        vertices.add(u)
        vertices.add(v)

    dsu = DSU(list(vertices))
    # sort edges by nondecreasing weight
    edges_sorted = sorted(edges, key=lambda e: e[2])

    mst: List[Edge] = []
    total = 0.0

    for u, v, w in edges_sorted:
        if dsu.union(u, v):          # only add if it doesn't form a cycle
            mst.append((u, v, w))
            total += w
            if len(mst) == len(vertices) - 1:  # early stop if connected
                break

    return total, mst


# -------- Example usage --------
if __name__ == "__main__":
    # Graph example
    edges = [
        ("a", "b", 4),
        ("a", "h", 8),
        ("b", "h", 11),
        ("b", "c", 8),
        ("c", "d", 7),
        ("c", "f", 4),
        ("c", "i", 2),
        ("d", "e", 9),
        ("d", "f", 14),
        ("e", "f", 10),
        ("f", "g", 2),
        ("g", "h", 1),
        ("g", "i", 6),
        ("h", "i", 7),
    ]

    total_weight, mst_edges = kruskal_mst(edges)
    print("MST total weight:", total_weight)
    print("MST edges:")
    for e in mst_edges:
        print(e)