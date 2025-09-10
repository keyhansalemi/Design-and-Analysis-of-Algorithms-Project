# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009

def recursive_power(a, n):
    """ Recursive function to compute a^n """
    # Base case
    if n == 0:
        return 1
    else:
        # Recursive step: a * a^(n-1)
        return a * recursive_power(a, n - 1)

# Example test
if __name__ == "__main__":
    a = 2
    n = 6
    result = recursive_power(a, n)
    print(f"{a}^{n} = {result}")