"""
Day 7 - Intermediate Exercises
Covers: 5. Big-O Analysis, 6. Linked List Basics, 7. Stack (LIFO), 8. Queue (FIFO)
"""

from collections import deque


# ---------------------------------------------------------------------------
# 5. Big-O Analysis
# ---------------------------------------------------------------------------
def find_max(numbers):
    # O(n) - a single pass through the list
    biggest = numbers[0]
    for number in numbers:
        if number > biggest:
            biggest = number
    return biggest


def has_duplicate_pair(numbers):
    # O(n^2) - a loop nested inside another loop over the same data
    for i in range(len(numbers)):
        for j in range(len(numbers)):
            if i != j and numbers[i] == numbers[j]:
                return True
    return False


# ---------------------------------------------------------------------------
# 6. Linked List Basics
# ---------------------------------------------------------------------------
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def print_list(self):
        current = self.head
        values = []
        while current is not None:
            values.append(str(current.value))
            current = current.next
        print(" -> ".join(values) + " -> None")


# ---------------------------------------------------------------------------
# 7. Stack (LIFO)
# ---------------------------------------------------------------------------
class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)  # O(1)

    def pop(self):
        return self._items.pop()  # O(1)

    def peek(self):
        return self._items[-1] if self._items else None

    def is_empty(self):
        return len(self._items) == 0


def reverse_string(text):
    stack = Stack()
    for character in text:
        stack.push(character)
    reversed_text = ""
    while not stack.is_empty():
        reversed_text += stack.pop()
    return reversed_text


# ---------------------------------------------------------------------------
# 8. Queue (FIFO) - simulate a bank queue
# ---------------------------------------------------------------------------
class BankQueue:
    def __init__(self):
        self._customers = deque()

    def enqueue(self, customer):
        self._customers.append(customer)  # O(1) - joins the back
        print(f"{customer} joined the queue.")

    def dequeue(self):
        if not self._customers:
            print("No customers waiting.")
            return None
        customer = self._customers.popleft()  # O(1) - serves the front
        print(f"Now serving: {customer}")
        return customer


if __name__ == "__main__":
    print("--- 5. Big-O analysis ---")
    numbers = [4, 9, 1, 7, 3]
    print(f"Max of {numbers}: {find_max(numbers)}")  # O(n)
    print(f"Has duplicate pair? {has_duplicate_pair([1, 2, 3, 2])}")  # O(n^2)

    print("\n--- 6. Linked List ---")
    linked_list = LinkedList()
    for name in ["Almaz", "Dawit", "Hanna"]:
        linked_list.append(name)
    linked_list.print_list()

    print("\n--- 7. Stack: reverse a string ---")
    original = "Addis Ababa"
    print(f"'{original}' reversed -> '{reverse_string(original)}'")

    print("\n--- 8. Queue: bank service line ---")
    line = BankQueue()
    for customer in ["Selam", "Kebede", "Marta"]:
        line.enqueue(customer)
    line.dequeue()
    line.dequeue()
