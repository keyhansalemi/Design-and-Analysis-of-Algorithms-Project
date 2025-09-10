# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009

def recursive_division(a, b):
    """ Recursive function to compute quotient and remainder of a divided by b """
    # Base case: if a < b, quotient is 0 and remainder is a
    if a < b:
        return 0, a
    else:
        # Recursive step:
        # Subtract b once, add 1 to quotient
        quotient, remainder = recursive_division(a - b, b)
        return quotient + 1, remainder

# Example test
if __name__ == "__main__":
    a = 23
    b = 5
    quotient, remainder = recursive_division(a, b)
    print(f"{a} divided by {b}: quotient = {quotient}, remainder = {remainder}")