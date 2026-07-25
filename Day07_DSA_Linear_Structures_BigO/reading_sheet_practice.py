"""
Day 7 Reading Sheet - Exercises (practice.py)
Source: CodeOps_M1_D07_Reading_Sheet_DSA_Linear_Structures_BigO.pdf

1. Name the Big-O of five snippets
2. List vs dict lookup timing
3. Build a Stack, use it to reverse a list of names
4. Build a Queue with collections.deque
5. Singly linked list with push_front and print_all
"""

import time
from collections import deque


# ---------------------------------------------------------------------------
# 1. Name the Big-O
# ---------------------------------------------------------------------------
def big_o_examples(data, lookup_dict):
    first_item = data[0]                       # O(1)  - direct index access
    for _ in data:                              # O(n)  - one pass over n items
        pass
    for _ in data:                               # O(n^2) - nested loop over the same data
        for _ in data:
            pass
    _ = lookup_dict.get("some-key")             # O(1)  - hash-based lookup
    # Binary search (halves the search space each step)         O(log n)
    return first_item


# ---------------------------------------------------------------------------
# 2. List vs dict lookup timing
# ---------------------------------------------------------------------------
def time_list_vs_dict_lookup(size=100_000):
    account_list = [f"ACC-{i}" for i in range(size)]
    account_dict = {f"ACC-{i}": True for i in range(size)}
    target = f"ACC-{size - 1}"  # near the end -> worst case for the list

    start = time.perf_counter()
    target in account_list
    print(f"List lookup:  {time.perf_counter() - start:.6f} s")

    start = time.perf_counter()
    target in account_dict
    print(f"Dict lookup:  {time.perf_counter() - start:.6f} s")


# ---------------------------------------------------------------------------
# 3. Build a Stack
# ---------------------------------------------------------------------------
class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        return self._items.pop()

    def peek(self):
        return self._items[-1] if self._items else None

    def is_empty(self):
        return len(self._items) == 0


def reverse_names(names):
    stack = Stack()
    for name in names:
        stack.push(name)
    reversed_names = []
    while not stack.is_empty():
        reversed_names.append(stack.pop())
    return reversed_names


# ---------------------------------------------------------------------------
# 4. Build a Queue
# ---------------------------------------------------------------------------
def simulate_service_line():
    queue = deque()
    for customer in ["Almaz", "Dawit", "Hanna", "Bereket", "Selam"]:
        queue.append(customer)  # enqueue
        print(f"{customer} joined the line.")

    print("Serving customers in order:")
    while queue:
        print(f"Now serving: {queue.popleft()}")  # dequeue


# ---------------------------------------------------------------------------
# 5. Singly linked list with push_front
# ---------------------------------------------------------------------------
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def push_front(self, value):
        node = Node(value)
        node.next = self.head
        self.head = node  # O(1) - just repoint the head

    def print_all(self):
        current = self.head
        values = []
        while current is not None:
            values.append(str(current.value))
            current = current.next
        print(" -> ".join(values) + " -> None")


if __name__ == "__main__":
    print("--- 1. Big-O examples ---")
    big_o_examples([1, 2, 3], {"a": 1})

    print("\n--- 2. List vs dict lookup ---")
    time_list_vs_dict_lookup()

    print("\n--- 3. Stack: reverse a list of names ---")
    names = ["Almaz", "Dawit", "Hanna"]
    print(f"Original: {names}")
    print(f"Reversed: {reverse_names(names)}")

    print("\n--- 4. Queue: bank service line ---")
    simulate_service_line()

    print("\n--- 5. Linked list push_front ---")
    linked_list = LinkedList()
    for name in ["Almaz", "Dawit", "Hanna"]:
        linked_list.push_front(name)
    linked_list.print_all()  # prints in reverse insertion order
