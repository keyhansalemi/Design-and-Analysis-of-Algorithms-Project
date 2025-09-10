# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009

import sys

def matrix_chain_order(dims):

    n = len(dims) - 1
    
    # m[i][j] stores the minimum number of scalar multiplications needed
    # to compute the matrix A[i]...A[j].
    m = [[0 for _ in range(n + 1)] for _ in range(n + 1)]

    # l is the chain length.
    for l in range(2, n + 1):
        for i in range(1, n - l + 2):
            j = i + l - 1
            m[i][j] = sys.maxsize
            
            # Find the optimal split point 'k'
            for k in range(i, j):
                # Calculate cost of multiplying subproblems and the final two matrices
                q = m[i][k] + m[k + 1][j] + dims[i - 1] * dims[k] * dims[j]
                
                # Update the minimum cost
                if q < m[i][j]:
                    m[i][j] = q

    return m[1][n]


if __name__ == "__main__":
    matrix_dimensions = [10, 20, 50, 1, 100]
    min_cost = matrix_chain_order(matrix_dimensions)
    print(f"The minimum number of scalar multiplications is: {min_cost}")
