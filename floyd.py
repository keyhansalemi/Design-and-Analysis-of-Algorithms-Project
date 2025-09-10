# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009
def floyd(graph):
    V = len(graph)
    for k in range(V):

        for i in range(V):

            for j in range(V):
                if ((graph[i][j] == -1 or 
                    graph[i][j] > (graph[i][k] + graph[k][j]))
                    and (graph[k][j] != -1 and graph[i][k] != -1)):
                    graph[i][j] = graph[i][k] + graph[k][j]

if __name__ == "__main__":
    graph = [
        [0, 5, -1, -1],
        [50, 0, 15, 5],
        [30, -1, 0, 15],
        [15, -1, 5, 0],
    ]
    
    floyd(graph)
    for i in range(len(graph)):
        for j in range(len(graph)):
            print(graph[i][j], end=" ")
        print()