# Day 9 Exercises - Basic Level
# DSA III - Trees, Graphs & Heaps

import heapq


# 1. TREE BASICS
# A tree node has a name and a list of children. Building a small
# bank hierarchy: Head Office -> branches -> roles.

class TreeNode:
    def __init__(self, name):
        self.name = name
        self.children = []

    def add_child(self, child_node):
        self.children.append(child_node)


def print_tree(node, level=0):
    print("  " * level + "- " + node.name)
    for child in node.children:
        print_tree(child, level + 1)


print("--- 1. Tree Basics ---")

head_office = TreeNode("Head Office")

bole_branch = TreeNode("Bole Branch")
bole_branch.add_child(TreeNode("Teller"))
bole_branch.add_child(TreeNode("Loan Officer"))

piassa_branch = TreeNode("Piassa Branch")

head_office.add_child(bole_branch)
head_office.add_child(piassa_branch)

print_tree(head_office)


# 2. BINARY SEARCH TREE
# Each node has a value, a left child (smaller values) and a right
# child (larger values).

class BSTNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def bst_insert(root, value):
    if root is None:
        return BSTNode(value)

    if value < root.value:
        root.left = bst_insert(root.left, value)
    else:
        root.right = bst_insert(root.right, value)

    return root


def bst_search(root, value):
    if root is None:
        return False
    if root.value == value:
        return True
    elif value < root.value:
        return bst_search(root.left, value)
    else:
        return bst_search(root.right, value)


print("\n--- 2. Binary Search Tree ---")

bst_root = None
for value in [50, 30, 70, 20, 40, 60]:
    bst_root = bst_insert(bst_root, value)

print("Does 40 exist?", bst_search(bst_root, 40))
print("Does 100 exist?", bst_search(bst_root, 100))


# 3. GRAPH BASICS
# A graph of customers where an edge means a money transfer happened
# between the two customers. Stored as an adjacency list (a dict).

customer_graph = {
    "Almaz": ["Dawit", "Tigist"],
    "Dawit": ["Almaz", "Hanna"],
    "Tigist": ["Almaz"],
    "Hanna": ["Dawit"],
}


def print_graph(graph):
    for customer, connections in graph.items():
        print(f"  {customer} -> {connections}")


print("\n--- 3. Graph Basics ---")
print_graph(customer_graph)


# 4. HEAP BASICS
# Python's heapq is a min-heap, so store negative amounts to turn it
# into a max-heap (highest priority/amount pops first).

print("\n--- 4. Heap Basics ---")

urgent_transactions = []
heapq.heappush(urgent_transactions, (-5000, "Big Loan"))
heapq.heappush(urgent_transactions, (-200, "Small Deposit"))
heapq.heappush(urgent_transactions, (-10000, "Fraud Alert"))

priority, description = heapq.heappop(urgent_transactions)
print(f"Highest priority item: {description} (amount: {-priority})")
