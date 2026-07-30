# Day 8 Exercises - Advanced Level
# DSA II - Recursion, Searching & Sorting


# 6. RECURSIVE PROBLEMS

def reverse_string(text):
    # Base case: an empty (or single char) string is already reversed
    if len(text) <= 1:
        return text
    # Recursive case: reverse everything after the first character,
    # then put the first character at the end
    return reverse_string(text[1:]) + text[0]


def count_occurrences(numbers, target):
    # Base case: empty list has no occurrences
    if len(numbers) == 0:
        return 0
    # Check if the first item matches, then recurse on the rest
    is_match = 1 if numbers[0] == target else 0
    return is_match + count_occurrences(numbers[1:], target)


print("--- 6. Recursive Problems ---")
print("reverse_string('hello'):", reverse_string("hello"))
print("count_occurrences([1, 2, 3, 2, 2, 4], 2):", count_occurrences([1, 2, 3, 2, 2, 4], 2))


# 7. SORTING COMPARISON
# Selection Sort and Insertion Sort, counting comparisons and swaps
# so we can compare how much work each one does on the same list.

def selection_sort(arr):
    arr = arr.copy()
    n = len(arr)
    comparisons = 0
    swaps = 0

    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            comparisons += 1
            if arr[j] < arr[min_index]:
                min_index = j
        if min_index != i:
            arr[i], arr[min_index] = arr[min_index], arr[i]
            swaps += 1

    return arr, comparisons, swaps


def insertion_sort(arr):
    arr = arr.copy()
    comparisons = 0
    swaps = 0

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            comparisons += 1
            arr[j + 1] = arr[j]
            j -= 1
            swaps += 1
        if j >= 0:
            comparisons += 1  # counts the comparison that ended the while loop
        arr[j + 1] = key

    return arr, comparisons, swaps


print("\n--- 7. Sorting Comparison ---")
test_list = [64, 34, 25, 12, 22, 11, 90]

selection_result, selection_comparisons, selection_swaps = selection_sort(test_list)
print("Selection Sort:", selection_result)
print(f"  comparisons: {selection_comparisons}, swaps: {selection_swaps}")

insertion_result, insertion_comparisons, insertion_swaps = insertion_sort(test_list)
print("Insertion Sort:", insertion_result)
print(f"  comparisons: {insertion_comparisons}, swaps: {insertion_swaps}")


# 8. TWO POINTER TECHNIQUE
# On a sorted array, move a left pointer and a right pointer toward
# each other to find a pair that adds up to the target.

def two_sum_sorted(arr, target):
    left = 0
    right = len(arr) - 1

    while left < right:
        current_sum = arr[left] + arr[right]
        if current_sum == target:
            return arr[left], arr[right]
        elif current_sum < target:
            left += 1
        else:
            right -= 1

    return None


print("\n--- 8. Two Pointer Technique ---")
sorted_list = [11, 12, 22, 25, 34, 64, 90]
print("two_sum_sorted(sorted_list, 46):", two_sum_sorted(sorted_list, 46))
print("two_sum_sorted(sorted_list, 1000):", two_sum_sorted(sorted_list, 1000))
