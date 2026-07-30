# Day 8 Exercises - Basic Level
# DSA II - Recursion, Searching & Sorting


# 1. RECURSION BASICS
# A recursive function calls itself with a smaller input until it
# reaches a base case (the point where it stops calling itself).

def factorial_recursive(n):
    # Base case: factorial of 0 or 1 is 1
    if n <= 1:
        return 1
    # Recursive case: n! = n * (n-1)!
    return n * factorial_recursive(n - 1)


def factorial_iterative(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


print("--- 1. Recursion Basics ---")
print("factorial_recursive(5):", factorial_recursive(5))
print("factorial_iterative(5):", factorial_iterative(5))


# 2. RECURSION WITH LISTS
# Sum a list recursively by adding the first item to the sum of the rest.

def sum_list(numbers):
    # Base case: an empty list sums to 0
    if len(numbers) == 0:
        return 0
    # Recursive case: first item + sum of the remaining items
    return numbers[0] + sum_list(numbers[1:])


print("\n--- 2. Recursion with Lists ---")
print("sum_list([1, 2, 3, 4, 5]):", sum_list([1, 2, 3, 4, 5]))


# 3. LINEAR SEARCH
# Check every item one by one until the target is found.

def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


print("\n--- 3. Linear Search ---")
numbers = [64, 34, 25, 12, 22, 11, 90]
print("linear_search(numbers, 22):", linear_search(numbers, 22))
print("linear_search(numbers, 100):", linear_search(numbers, 100))


# 4. BINARY SEARCH
# Binary search needs a SORTED array because it repeatedly checks the
# middle element and decides to search the left half or the right half
# based on that comparison. If the array is not sorted, the middle
# value tells us nothing about which half the target could be in.

def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


print("\n--- 4. Binary Search ---")
sorted_numbers = sorted(numbers)
print("sorted array:", sorted_numbers)
print("binary_search(sorted_numbers, 22):", binary_search(sorted_numbers, 22))
print("binary_search(sorted_numbers, 100):", binary_search(sorted_numbers, 100))


# 5. BUBBLE SORT (prints the array after every pass)

def bubble_sort_with_passes(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        print(f"Pass {i + 1}: {arr}")
        # Stop early if no swaps were made (already sorted)
        if not swapped:
            break
    return arr


print("\n--- 5. Bubble Sort ---")
bubble_sort_with_passes([64, 34, 25, 12, 22, 11, 90])
