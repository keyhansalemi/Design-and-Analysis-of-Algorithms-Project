# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009
def find_min_max_divide_conquer(arr, low, high):
    # low = start
    # high = end
    # base case with one number
    if low == high:
        return arr[low], arr[low]

    # base case with two numbers
    if high == low + 1:
        if arr[low] < arr[high]:
            return arr[low], arr[high]
        else:
            return arr[high], arr[low]

    # divide
    mid = (low + high) // 2

    # recursive
    min1, max1 = find_min_max_divide_conquer(arr, low, mid)
    min2, max2 = find_min_max_divide_conquer(arr, mid + 1, high)

    # merge
    final_min = min(min1, min2)
    final_max = max(max1, max2)

    return final_min, final_max

# test
if __name__ == '__main__':
    my_array = [10, 70, 30, 80, 50, 22, 13, 90, 5, 100]


    min_val, max_val = find_min_max_divide_conquer(my_array, 0, len(my_array) - 1)

    print(f"original array: {my_array}")
    print(f"min: {min_val}")
    print(f"max: {max_val}")