# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009

def gcd_recursive(a, b):

    a = abs(a)
    b = abs(b)

    # base case
    if b == 0:
        return a
    # recursive step
    else:
        return gcd_recursive(b, a % b)

# test
if __name__ == '__main__':
    num1 = 48
    num2 = 18
    result = gcd_recursive(num1, num2)
    print(f"gcd {num1} and {num2} : {result}")


    num1 = 50
    num2 = 0
    result = gcd_recursive(num1, num2)
    print(f" gcd {num1} and {num2} : {result}")