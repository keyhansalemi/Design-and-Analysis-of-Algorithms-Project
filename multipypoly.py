# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009

def add_polynomials(A, B):
    """ Add two polynomials """
    n = max(len(A), len(B))
    result = [0] * n
    for i in range(len(A)):
        result[i] += A[i]
    for i in range(len(B)):
        result[i] += B[i]
    return result

def subtract_polynomials(A, B):
    """ Subtract two polynomials """
    n = max(len(A), len(B))
    result = [0] * n
    for i in range(len(A)):
        result[i] += A[i]
    for i in range(len(B)):
        result[i] -= B[i]
    return result

def multiply_polynomials_divide_conquer(A, B):
    """ Multiply two polynomials using Divide and Conquer """
    n = max(len(A), len(B))

    # Base case: single coefficient
    if n == 1:
        return [A[0] * B[0]]

    # Pad polynomials to ensure equal length
    while len(A) < n:
        A.append(0)
    while len(B) < n:
        B.append(0)

    m = n // 2

    # Split the polynomials into low and high parts
    A_low = A[:m]
    A_high = A[m:]
    B_low = B[:m]
    B_high = B[m:]

    # Recursive calls
    z0 = multiply_polynomials_divide_conquer(A_low, B_low)
    z2 = multiply_polynomials_divide_conquer(A_high, B_high)

    # (A_low + A_high) * (B_low + B_high)
    A_low_high = add_polynomials(A_low, A_high)
    B_low_high = add_polynomials(B_low, B_high)

    z1 = multiply_polynomials_divide_conquer(A_low_high, B_low_high)
    z1 = subtract_polynomials(z1, add_polynomials(z0, z2))

    # Assemble the final result
    result = [0] * (2 * n - 1)

    # Add z0
    for i in range(len(z0)):
        result[i] += z0[i]

    # Add z1 shifted by m (corresponds to x^m)
    for i in range(len(z1)):
        result[i + m] += z1[i]

    # Add z2 shifted by 2*m (corresponds to x^(2m))
    for i in range(len(z2)):
        result[i + 2 * m] += z2[i]

    return result

# Example test
if __name__ == "__main__":
    A = [3, 2]    # Represents 3 + 2x + 5x^2
    B = [5, 1]    # Represents 5 + 1x + 2x^2

    result = multiply_polynomials_divide_conquer(A, B)
    print("Result:", result)