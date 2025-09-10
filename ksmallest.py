# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009

def select(arr, k):
    def partition(arr, pivot):
        low = [x for x in arr if x < pivot]
        high = [x for x in arr if x > pivot]
        equal = [x for x in arr if x == pivot]
        return low, equal, high

    def median_of_medians(arr):
        # Split arr into groups of 5
        chunks = [arr[i:i+5] for i in range(0, len(arr), 5)]
        medians = [sorted(chunk)[len(chunk)//2] for chunk in chunks]
        if len(medians) <= 5:
            return sorted(medians)[len(medians)//2]
        else:
            return median_of_medians(medians)

    n = len(arr)
    if n <= 25:
        return sorted(arr)[k-1]

    pivot = median_of_medians(arr)
    low, equal, high = partition(arr, pivot)

    if k <= len(low):
        return select(low, k)
    elif k <= len(low) + len(equal):
        return pivot
    else:
        return select(high, k - len(low) - len(equal))
arr = [12, 3, 5, 7, 4, 19, 26, 23, 1, 9, 15, 8, 6, 11, 2]
k = 5
print(f"The {k}-th smallest element is:", select(arr, k))