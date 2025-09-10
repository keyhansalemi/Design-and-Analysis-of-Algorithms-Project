# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009

import numpy as np

def split_matrix(A):
    """
    divide in 4 sections
    """
    n = len(A)
    mid = n // 2
    A11 = A[:mid, :mid]
    A12 = A[:mid, mid:]
    A21 = A[mid:, :mid]
    A22 = A[mid:, mid:]
    return A11, A12, A21, A22

def dc_matrix_multiply(A, B):

    n = len(A)

    # base case
    if n == 1:
        return A * B

    # divide
    A11, A12, A21, A22 = split_matrix(A)
    B11, B12, B21, B22 = split_matrix(B)

    # recursive
    C11 = dc_matrix_multiply(A11, B11) + dc_matrix_multiply(A12, B21)
    C12 = dc_matrix_multiply(A11, B12) + dc_matrix_multiply(A12, B22)
    C21 = dc_matrix_multiply(A21, B11) + dc_matrix_multiply(A22, B21)
    C22 = dc_matrix_multiply(A21, B12) + dc_matrix_multiply(A22, B22)

    # merging submatrixes into one
    # np.vstack for connecting the vertical section and np.hstack for horizonal
    C = np.vstack((np.hstack((C11, C12)), np.hstack((C21, C22))))

    return C

# test
if __name__ == '__main__':
    # 4x4 matrixes
    n = 4
    A = np.random.randint(10, size=(n, n))
    B = np.random.randint(10, size=(n, n))

    print("Matrix A:\n", A)
    print("\nMatrix B:\n", B)


    C_divide_conquer = dc_matrix_multiply(A, B)
    print("\nResult using Divide and Conquer:\n", C_divide_conquer)

    # to validate the result with correct answer using numpy function
    C_numpy = np.dot(A, B)
    print("\nResult using NumPy (for verification):\n", C_numpy)

