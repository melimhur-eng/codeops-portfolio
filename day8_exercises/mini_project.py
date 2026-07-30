# Day 8 Mini Project: Bank Transaction Analyzer
# For the console app of Addis Bank.
# Demonstrates recursion, searching, and sorting.

# A transaction is a simple dictionary with amount, date, and type.
transactions = [
    {"amount": 1500, "date": "2026-01-05", "type": "deposit"},
    {"amount": 200, "date": "2026-01-10", "type": "withdrawal"},
    {"amount": 5000, "date": "2026-01-02", "type": "deposit"},
    {"amount": 750, "date": "2026-01-20", "type": "withdrawal"},
    {"amount": 3200, "date": "2026-01-15", "type": "deposit"},
]


# RECURSIVE FUNCTION TO CALCULATE TOTAL BALANCE
# Deposits add to the balance, withdrawals subtract from it.

def calculate_balance(transaction_list):
    # Base case: no transactions left means no more balance to add
    if len(transaction_list) == 0:
        return 0

    first = transaction_list[0]
    amount = first["amount"] if first["type"] == "deposit" else -first["amount"]

    # Recursive case: this transaction's effect + the rest of the list
    return amount + calculate_balance(transaction_list[1:])


# SORT TRANSACTIONS BY AMOUNT OR DATE
# Insertion sort is used here since it is simple and works well on
# small lists like a day's worth of transactions.

def sort_transactions(transaction_list, key):
    arr = transaction_list.copy()

    for i in range(1, len(arr)):
        current = arr[i]
        j = i - 1
        while j >= 0 and arr[j][key] > current[key]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = current

    return arr


# LINEAR SEARCH FOR UNSORTED DATA
# Find every transaction that matches an exact amount.

def linear_search_by_amount(transaction_list, amount):
    for transaction in transaction_list:
        if transaction["amount"] == amount:
            return transaction
    return None


# BINARY SEARCH AFTER SORTING (must be sorted by amount first)

def binary_search_by_amount(sorted_by_amount, amount):
    low = 0
    high = len(sorted_by_amount) - 1

    while low <= high:
        mid = (low + high) // 2
        mid_amount = sorted_by_amount[mid]["amount"]

        if mid_amount == amount:
            return sorted_by_amount[mid]
        elif mid_amount < amount:
            low = mid + 1
        else:
            high = mid - 1

    return None


# BONUS: RECURSIVE REPORT
# Recursively collect all transactions above a given threshold.

def transactions_above_threshold(transaction_list, threshold):
    # Base case: no transactions left
    if len(transaction_list) == 0:
        return []

    first = transaction_list[0]
    rest_report = transactions_above_threshold(transaction_list[1:], threshold)

    if first["amount"] > threshold:
        return [first] + rest_report
    return rest_report


def print_transactions(transaction_list):
    for t in transaction_list:
        print(f"  {t['date']} | {t['type']:10} | {t['amount']}")


# --- Demo ---
print("--- Addis Bank Transaction Analyzer ---")

print("\nAll transactions:")
print_transactions(transactions)

print("\nTotal balance:", calculate_balance(transactions))

print("\nSorted by amount:")
sorted_by_amount = sort_transactions(transactions, "amount")
print_transactions(sorted_by_amount)

print("\nSorted by date:")
sorted_by_date = sort_transactions(transactions, "date")
print_transactions(sorted_by_date)

print("\nLinear search for amount 750:")
print(" ", linear_search_by_amount(transactions, 750))

print("\nBinary search for amount 3200 (on data sorted by amount):")
print(" ", binary_search_by_amount(sorted_by_amount, 3200))

print("\nBonus - transactions above 1000:")
print_transactions(transactions_above_threshold(transactions, 1000))
