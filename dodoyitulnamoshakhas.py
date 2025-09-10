# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009

def binary_search_recursive(arr, target, low, high):

    if high >= low:
        mid = low + (high - low) // 2

        try:
            # reaching to the mid element
            current_element = arr[mid]

            if current_element == target:
                return mid
            elif current_element > target:
                return binary_search_recursive(arr, target, low, mid - 1)
            else:
                return binary_search_recursive(arr, target, mid + 1, high)

        except IndexError:
            # if the index is out of range, it means we should search in the lower part
            return binary_search_recursive(arr, target, low, mid - 1)

    else:
        # if low>high, the element is not found
        return -1

def search_unknown_length(arr, target):

    # find the range of search
    low = 0
    high = 1


    # we will expand the range when we did not reach to the end of array and the element in index high is less than the target
    try:
        while arr[high] < target:
            low = high
            high *= 2
    except IndexError:

        # if high is greater than the length, we reach the end
        # the range of search is the same as before between low and high
        pass

    # binary search in known range
    return binary_search_recursive(arr, target, low, high)

# test
if __name__ == '__main__':
    # we assume we do not know the length
    infinite_list = [2, 5, 7, 9, 10, 13, 16, 18, 22, 25, 29, 34, 40, 50, 61, 75, 80]

    target1 = 16
    result1 = search_unknown_length(infinite_list, target1)
    if result1 != -1:
        print(f"number {target1} in index {result1} is found")
    else:
        print(f"number {target1} is not existed")


    target2 = 30
    result2 = search_unknown_length(infinite_list, target2)
    if result2 != -1:
        print(f"number {target2} in index {result2} is found")
    else:
        print(f"number{target2} is not existed")
