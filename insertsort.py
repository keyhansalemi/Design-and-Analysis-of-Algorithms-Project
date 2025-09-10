# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009
def insertion_sort(arr):

    # start with index 1
    for i in range(1, len(arr)):
        # key is the one that we want to sort it
        key = arr[i]

        # last sorted number in the array
        j = i - 1

        # عناصر بخش مرتب شده (arr[0...i-1]) را که بزرگتر از key هستند،
        # یک خانه به سمت راست منتقل می‌کنیم تا برای key جا باز شود.
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1

        # sorting the key
        arr[j + 1] = key

    return arr

# test
if __name__ == '__main__':
    my_array = [12, 11, 13, 5, 6]
    print(f"original array: {my_array}")
    sorted_array = insertion_sort(list(my_array))
    print(f"sorted array: {sorted_array}")