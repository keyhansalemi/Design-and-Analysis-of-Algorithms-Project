# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009

def pascal_combination(n, k):
    """ Recursive computation of C(n, k) using Pascal's Triangle """
    # Base cases: edges of Pascal's Triangle
    if k == 0 or k == n:
        return 1
    else:
        # Pascal's rule: C(n, k) = C(n-1, k-1) + C(n-1, k)
        return pascal_combination(n - 1, k - 1) + pascal_combination(n - 1, k)

# Example test
if __name__ == "__main__":
    n = 6
    k = 3
    result = pascal_combination(n, k)
    print(f"C({n}, {k}) using Pascal's method = {result}")