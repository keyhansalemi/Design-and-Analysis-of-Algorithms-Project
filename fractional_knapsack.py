# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009

def fractional_knapsack(p, w, capacity):
    n = len(p)
    x = [0.0] * n

    # Calculate value-to-weight ratio and sort by it in descending order
    ratio = [(p[i] / w[i], i) for i in range(n)]
    ratio.sort(reverse=True)

    rc = capacity
    for r, i in ratio:
        if w[i] <= rc:
            x[i] = 1
            rc -= w[i]
        else:
            x[i] = rc / w[i]
            break

    return x
profits = [25, 24, 15]
weights = [18, 15, 10]
capacity = 20

fractions = fractional_knapsack(profits, weights, capacity)
print("Fractions of items taken:", fractions)