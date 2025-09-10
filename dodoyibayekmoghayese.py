# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009
def binary_search_recursive_one_comp(arr, target, low, high):
    # low = start, high = end
    # base case with one number
    if low == high:
        return low


    mid = low + (high - low) // 2

    # only one comparison in each round
    if target > arr[mid]:

        return binary_search_recursive_one_comp(arr, target, mid + 1, high)
    else: # target <= arr[mid]

        return binary_search_recursive_one_comp(arr, target, low, mid)


def binary_search(arr, target):

    if not arr:
        return -1

    n = len(arr)


    potential_index = binary_search_recursive_one_comp(arr, target, 0, n - 1)


    if arr[potential_index] == target:
        return potential_index
    else:
        return -1

# test
if __name__ == '__main__':
    sorted_list = [2, 5, 7, 8, 11, 12, 25, 30]

    target1 = 11
    result1 = binary_search(sorted_list, target1)
    if result1 != -1:
        print(f"number {target1} in {result1} is found")
    else:
        print(f"number {target1} is not existed")

