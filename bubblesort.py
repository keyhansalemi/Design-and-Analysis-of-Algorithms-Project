# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009
def bubble_sort_basic(arr):

    n = len(arr)

    for i in range(n):
        # for every iteration, compare two adjacent numbers

        for j in range(0, n - i - 1):
            # if the next one is smaller, swap
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# test
if __name__ == '__main__':
    my_array = [64, 34, 25, 12, 22, 11, 90]
    print(f"original: {my_array}")
    sorted_array = bubble_sort_basic(list(my_array))
    print(f"sorted: {sorted_array}")