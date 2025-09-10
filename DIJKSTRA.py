# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009

import heapq


def dijkstra(graph, start_node):
    # Initialize distances and parents
    distances = {node: float('infinity') for node in graph}
    distances[start_node] = 0
    parents = {node: None for node in graph}

    # Priority queue
    priority_queue = [(0, start_node)]

    while priority_queue:
        #  Extract the node with the minimum distance
        current_distance, current_node = heapq.heappop(priority_queue)

        # If the extracted distance is greater than the recorded distance, skip
        if current_distance > distances[current_node]:
            continue

        #  Relax
        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight

            # Relaxation step
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                parents[neighbor] = current_node
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances, parents


# Example
if __name__ == "__main__":

    graph = {
        's': {'x': 10, 'y': 5},
        'x': {'y': 3},
        'y': {'x': 4, 'z': 1},
        'z': {'x': 2}
    }

    start_node = 's'
    shortest_distances, parent_tree = dijkstra(graph, start_node)

    print(f"Shortest distances from node '{start_node}':")
    for node, dist in sorted(shortest_distances.items()):
        print(f"  - To node '{node}': {dist}")

    print("\nParent tree for the shortest paths:")
    for node, parent in sorted(parent_tree.items()):
        print(f"  - Node '{node}' parent is '{parent}'")