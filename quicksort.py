# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009
def partition(arr, low, high):

    # low = start
    # high = end
    pivot = arr[high]


    i = low - 1

    for j in range(low, high):
        # check with pivot
        if arr[j] <= pivot:
            i += 1
            # sowap with the number in j
            arr[i], arr[j] = arr[j], arr[i]


    # put the pivot in right place after the last smaller number
    arr[i + 1], arr[high] = arr[high], arr[i + 1]


    return i + 1

def quick_sort_recursive(arr, low, high):

    if low < high:

        pi = partition(arr, low, high)

        # sorting before partition
        quick_sort_recursive(arr, low, pi - 1)

        # after partition
        quick_sort_recursive(arr, pi + 1, high)

def quick_sort(arr):

    quick_sort_recursive(arr, 0, len(arr) - 1)
    return arr

# test
if __name__ == '__main__':
    my_array = [10, 7, 8, 9, 1, 5]
    print(f"original array: {my_array}")
    sorted_array = quick_sort(list(my_array))
    print(f"sorted: {sorted_array}")