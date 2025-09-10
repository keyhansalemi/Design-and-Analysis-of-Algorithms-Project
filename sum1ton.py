# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009
def recursive_sum(n):
    """ Recursive function to compute sum of numbers from 1 to n """
    # Base case
    if n == 1:
        return 1
    else:
        # Recursive step: n + sum of (1 to n-1)
        return n + recursive_sum(n - 1)

# Example test
if __name__ == "__main__":
    n = 11
    result = recursive_sum(n)
    print(f"Sum of numbers from 1 to {n} is: {result}")