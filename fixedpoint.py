# Keyhan Salemi 1400010121017
# Kiarash Gerayeli 1400010121009

def fixed_point_recursive(arr, low, high):
    """ Recursive binary search to find index i such that arr[i] == i """
    if low > high:
        return -1  # No fixed point found

    mid = (low + high) // 2

    if arr[mid] == mid:
        return mid  # Fixed point found
    elif arr[mid] > mid:
        # Search in the left half
        return fixed_point_recursive(arr, low, mid - 1)
    else:
        # Search in the right half
        return fixed_point_recursive(arr, mid + 1, high)

# Example test
if __name__ == "__main__":
    arr = [-10, -5, 0, 3, 7, 9, 12]
    index = fixed_point_recursive(arr, 0, len(arr) - 1)

    if index != -1:
        print(f"Fixed point found at index {index}, value = {arr[index]}")
    else:
        print("No fixed point found in the array")