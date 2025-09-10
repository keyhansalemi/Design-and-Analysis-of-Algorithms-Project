# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009
def recursive_binary_search(arr, target, low, high):
    """ Recursive binary search to find target in sorted array """
    if low > high:
        # Base case: target not found
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid  # Target found at index mid
    elif arr[mid] < target:
        # Search in the right half
        return recursive_binary_search(arr, target, mid + 1, high)
    else:
        # Search in the left half
        return recursive_binary_search(arr, target, low, mid - 1)

# Example test
if __name__ == "__main__":
    arr = [2, 4, 7, 10, 15, 20, 25, 30]
    target = 15

    index = recursive_binary_search(arr, target, 0, len(arr) - 1)
    if index != -1:
        print(f"Target {target} found at index {index}")
    else:
        print(f"Target {target} not found in the array")