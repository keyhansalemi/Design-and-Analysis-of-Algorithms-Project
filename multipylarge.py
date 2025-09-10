# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009

def karatsuba(x, y):
    """ Multiply two large integers using Divide and Conquer (Karatsuba Algorithm) """

    # Base case for recursion: small numbers are directly multiplied
    if x < 10 or y < 10:
        return x * y

    # Calculate the size of the numbers
    n = max(len(str(x)), len(str(y)))
    m = n // 2

    # Split x into two parts
    high_x = x // 10**m
    low_x = x % 10**m

    # Split y into two parts
    high_y = y // 10**m
    low_y = y % 10**m

    # 3 recursive calls
    z0 = karatsuba(low_x, low_y)
    z2 = karatsuba(high_x, high_y)
    z1 = karatsuba((low_x + high_x), (low_y + high_y)) - z2 - z0

    # Combine the results
    return (z2 * 10**(2 * m)) + (z1 * 10**m) + z0

# Example test
if __name__ == "__main__":
    num1 = 12345678901234567890
    num2 = 98765432109876543210

    result = karatsuba(num1, num2)
    print("Result:", result)