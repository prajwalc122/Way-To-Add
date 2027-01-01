def get_first(arr):
    return arr[0]

def binary_search(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1

numbers = [10, 20, 30, 40, 50, 55]

print("Constant time example, first element is", get_first(numbers))
print("Logarithmic time example, position of 60 is", binary_search(numbers, 60))
