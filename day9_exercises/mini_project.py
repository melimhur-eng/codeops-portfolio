# Day 9 Mini Project: Addis Bank Network & Priority System
# Combines a Tree (branch hierarchy), a Graph (customer transfers),
# a Heap (urgent transactions), and a BST (customer accounts).

import heapq
from collections import deque


# --- TREE: bank branch hierarchy ---
# Time complexity: adding a child is O(1). Printing the whole tree is
# O(n), since every node is visited once.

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


# --- BST: customer accounts, searchable by account number ---
# Time complexity: insert and search are O(log n) on a balanced tree,
# O(n) in the worst case (an unbalanced/sorted-insert tree).

class BSTNode:
    def __init__(self, account_number, customer_name):
        self.account_number = account_number
        self.customer_name = customer_name
        self.left = None
        self.right = None


def bst_insert(root, account_number, customer_name):
    if root is None:
        return BSTNode(account_number, customer_name)

    if account_number < root.account_number:
        root.left = bst_insert(root.left, account_number, customer_name)
    else:
        root.right = bst_insert(root.right, account_number, customer_name)

    return root


def bst_search(root, account_number):
    if root is None:
        return None
    if root.account_number == account_number:
        return root.customer_name
    elif account_number < root.account_number:
        return bst_search(root.left, account_number)
    else:
        return bst_search(root.right, account_number)


# --- GRAPH: customer money transfer network ---
# Time complexity: adding a connection is O(1). BFS/DFS visit every
# node and edge once, so both are O(V + E).

customer_graph = {}


def add_customer_connection(graph, customer_a, customer_b):
    graph.setdefault(customer_a, [])
    graph.setdefault(customer_b, [])
    if customer_b not in graph[customer_a]:
        graph[customer_a].append(customer_b)
    if customer_a not in graph[customer_b]:
        graph[customer_b].append(customer_a)


def bfs(graph, start):
    if start not in graph:
        return []

    visited = {start}
    queue = deque([start])
    order = []

    while queue:
        current = queue.popleft()
        order.append(current)
        for neighbour in graph[current]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)

    return order


# --- HEAP: urgent transactions priority queue ---
# Time complexity: push and pop are both O(log n).

urgent_transactions = []


def add_urgent_transaction(amount, description):
    # Negate the amount so the highest amount pops first (max-heap
    # behaviour on top of Python's min-heap).
    heapq.heappush(urgent_transactions, (-amount, description))


def process_highest_priority():
    if not urgent_transactions:
        print("No urgent transactions to process.")
        return
    amount, description = heapq.heappop(urgent_transactions)
    print(f"Processing: {description} (amount: {-amount})")


# --- Set up starting data ---

head_office = TreeNode("Head Office")
bole_branch = TreeNode("Bole Branch")
head_office.add_child(bole_branch)

account_tree = None
account_tree = bst_insert(account_tree, 1001, "Almaz")
account_tree = bst_insert(account_tree, 1002, "Dawit")
account_tree = bst_insert(account_tree, 1003, "Tigist")

add_customer_connection(customer_graph, "Almaz", "Dawit")
add_customer_connection(customer_graph, "Dawit", "Tigist")


# --- Menu ---

def show_menu():
    print("\n--- Addis Bank Network & Priority System ---")
    print("1. Add new branch / employee (Tree)")
    print("2. Add money transfer connection (Graph)")
    print("3. Show all connected customers using BFS")
    print("4. Add urgent transaction (Heap)")
    print("5. Process highest priority transaction")
    print("6. Search for customer account in BST")
    print("7. Exit")


def run():
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            branch_name = input("New branch/employee name: ").strip()
            bole_branch.add_child(TreeNode(branch_name))
            print("Added. Current hierarchy:")
            print_tree(head_office)

        elif choice == "2":
            customer_a = input("First customer name: ").strip()
            customer_b = input("Second customer name: ").strip()
            add_customer_connection(customer_graph, customer_a, customer_b)
            print(f"Connected {customer_a} and {customer_b}.")

        elif choice == "3":
            start = input("Start customer name: ").strip()
            print("Connected customers (BFS):", bfs(customer_graph, start))

        elif choice == "4":
            description = input("Transaction description: ").strip()
            amount = float(input("Transaction amount: ").strip())
            add_urgent_transaction(amount, description)
            print("Urgent transaction added.")

        elif choice == "5":
            process_highest_priority()

        elif choice == "6":
            account_number = int(input("Account number to search: ").strip())
            result = bst_search(account_tree, account_number)
            if result:
                print(f"Found: account {account_number} belongs to {result}.")
            else:
                print(f"No account found with number {account_number}.")

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid option, please choose 1-7.")


if __name__ == "__main__":
    run()
