# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009
def recursive_interpolation_search(arr, target, low, high):
    """ Recursive interpolation search in sorted array """
    if low > high or target < arr[low] or target > arr[high]:
        # Base case: target not found or out of bounds
        return -1

    # Estimate the position using the interpolation formula
    pos = low + ((high - low) * (target - arr[low])) // (arr[high] - arr[low])

    if arr[pos] == target:
        return pos  # Target found
    elif arr[pos] < target:
        # Search in the right subarray
        return recursive_interpolation_search(arr, target, pos + 1, high)
    else:
        # Search in the left subarray
        return recursive_interpolation_search(arr, target, low, pos - 1)

# Example test
if __name__ == "__main__":
    arr = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
    target = 70

    index = recursive_interpolation_search(arr, target, 0, len(arr) - 1)
    if index != -1:
        print(f"Target {target} found at index {index}")
    else:
        print(f"Target {target} not found in the array")