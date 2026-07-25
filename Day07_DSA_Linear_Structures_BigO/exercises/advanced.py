"""
Day 7 - Advanced Exercises
Covers: 9. Performance Comparison, 10. Choose the Right Structure,
        11. Linked List vs Array
"""

import time
from collections import deque


# ---------------------------------------------------------------------------
# 9. Performance Comparison
# ---------------------------------------------------------------------------
def compare_search_list_vs_dict(size=100_000):
    numbers_list = list(range(size))
    numbers_dict = {n: True for n in range(size)}
    target = size - 1  # near the end, the worst case for a list search

    start = time.perf_counter()
    _ = target in numbers_list
    list_time = time.perf_counter() - start

    start = time.perf_counter()
    _ = target in numbers_dict
    dict_time = time.perf_counter() - start

    print(f"List search:  {list_time:.6f} seconds  (O(n))")
    print(f"Dict search:  {dict_time:.6f} seconds  (O(1) on average)")


def compare_insert_front_list_vs_deque(count=10_000):
    a_list = []
    start = time.perf_counter()
    for i in range(count):
        a_list.insert(0, i)  # O(n) each time -> O(n^2) total
    list_time = time.perf_counter() - start

    a_deque = deque()
    start = time.perf_counter()
    for i in range(count):
        a_deque.appendleft(i)  # O(1) each time -> O(n) total
    deque_time = time.perf_counter() - start

    print(f"list.insert(0, x) x {count}:      {list_time:.4f} seconds")
    print(f"deque.appendleft(x) x {count}:    {deque_time:.4f} seconds")


# ---------------------------------------------------------------------------
# 10. Choose the Right Structure
# ---------------------------------------------------------------------------
# - Checking if a username is already taken:
#     Use a set (or dict) of existing usernames -> O(1) membership check,
#     instead of scanning a list (O(n)) every time someone signs up.
#
# - Processing tasks in the order they arrive (customer support):
#     Use a Queue (FIFO) -> O(1) enqueue/dequeue, fair "first come, first
#     served" order.
#
# - Implementing "Undo" in a text editor:
#     Use a Stack (LIFO) -> the most recent action should be undone first,
#     push on every action and pop on undo, both O(1).
#
# - Storing student IDs for fast lookup:
#     Use a dict (hashmap) keyed by student ID -> O(1) lookup instead of
#     scanning a list of student records.


# ---------------------------------------------------------------------------
# 11. Linked List vs Array - remove the middle element
# ---------------------------------------------------------------------------
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


def remove_middle_from_list(items):
    # Array/list: O(n) - items after the middle all shift left by one.
    items = items.copy()
    middle_index = len(items) // 2
    items.pop(middle_index)
    return items


def remove_middle_from_linked_list(head, length):
    # Linked list: O(n) just to *find* the middle (must walk node by node),
    # but removing it once found is O(1) - just repoint one `next` pointer.
    if head is None:
        return head

    middle_index = length // 2
    if middle_index == 0:
        return head.next

    previous = head
    for _ in range(middle_index - 1):
        previous = previous.next
    previous.next = previous.next.next
    return head


def linked_list_to_list(head):
    values = []
    current = head
    while current is not None:
        values.append(current.value)
        current = current.next
    return values


def build_linked_list(values):
    head = None
    tail = None
    for value in values:
        node = Node(value)
        if head is None:
            head = node
            tail = node
        else:
            tail.next = node
            tail = node
    return head


if __name__ == "__main__":
    print("--- 9. List vs dict search ---")
    compare_search_list_vs_dict()

    print("\n--- 9. Insert at front: list vs deque ---")
    compare_insert_front_list_vs_deque()

    print("\n--- 10. See the comment block above for the written answers ---")

    print("\n--- 11. Remove the middle element ---")
    values = [1, 2, 3, 4, 5]
    print(f"Array before: {values}")
    print(f"Array after:  {remove_middle_from_list(values)}")

    head = build_linked_list(values)
    head = remove_middle_from_linked_list(head, len(values))
    print(f"Linked list after: {linked_list_to_list(head)}")

    print(
        "\nTrade-off: an array shifts every item after the removed one "
        "(O(n) moves). A linked list must still walk to the middle (O(n)), "
        "but the removal itself is a single O(1) pointer change."
    )
