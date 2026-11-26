def binary_search(arr, target, low, high):
  # Base case: search space is exhausted
  if low > high:
    return -1

  # Calculate midpoint safely to prevent integer overflow in other languages
  mid = (high + low) // 2

  # Base case: target found
  if arr[mid] == target:
    return mid

  # Recursive case: search left half
  elif target < arr[mid]:
    return binary_search(arr, target, low, mid - 1)

  # Recursive case: search right half
  else:
    return binary_search(arr, target, mid + 1, high)


# Usage
numbers = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
result = binary_search(numbers, 23, 0, len(numbers) - 1)
print(f"Target found at index: {result}")  # Output: 5
