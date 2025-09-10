# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009
def factorial_recursive(n):
    # Check if the number is valid
    if not isinstance(n, int) or n < 0:
        raise ValueError("must be positive")

    # base case
    if n == 0:
        return 1
    # recursive step
    else:
        return n * factorial_recursive(n - 1)

# test
if __name__ == '__main__':
    try:
        num = 5
        result = factorial_recursive(num)
        print(f"fact {num} : {result}")

        num = 10
        result = factorial_recursive(num)
        print(f"fact {num} : {result}")

        num = -3
        result = factorial_recursive(num)
        print(f"fact {num} : {result}")

    except ValueError as e:
        print(f"error: {e}") # reject case as a string or..