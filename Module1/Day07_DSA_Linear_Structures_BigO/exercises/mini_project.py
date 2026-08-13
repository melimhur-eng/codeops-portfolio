"""
Day 7 - Mini Project
Bank Customer Service Simulator

A menu-driven console program for Addis Bank Customer Service that uses:
- a Dictionary for O(1) customer lookup by account number.
- a Stack (per customer) for O(1) transaction history + "undo last transaction".
"""


class Customer:
    def __init__(self, name, account_number, balance=0):
        self.name = name
        self.account_number = account_number
        self.balance = balance
        self.history = []  # acts as a stack of (kind, amount) transactions

    def make_transaction(self, kind, amount):
        if kind == "deposit":
            self.balance += amount
        elif kind == "withdraw":
            if amount > self.balance:
                print("Insufficient funds.")
                return
            self.balance -= amount
        self.history.append((kind, amount))  # push - O(1)
        print(f"{kind.title()} of {amount} ETB recorded. New balance: {self.balance} ETB")

    def undo_last_transaction(self):
        if not self.history:
            print("No transactions to undo.")
            return
        kind, amount = self.history.pop()  # pop - O(1), most recent first (LIFO)
        # reverse the effect of the transaction we just popped
        if kind == "deposit":
            self.balance -= amount
        elif kind == "withdraw":
            self.balance += amount
        print(f"Undid {kind} of {amount} ETB. Balance is now {self.balance} ETB")

    def __str__(self):
        return f"#{self.account_number} {self.name}: {self.balance} ETB"


class CustomerService:
    def __init__(self):
        self.customers_by_number = {}  # dict -> O(1) lookup by account number
        self.__next_number = 5000

    def register_customer(self, name, balance=0):
        number = self.__next_number
        self.__next_number += 1
        self.customers_by_number[number] = Customer(name, number, balance)
        print(f"Registered {name} as account #{number}")
        return number

    def find_customer(self, number):
        # O(1) - a single dict lookup, no scanning through every customer.
        customer = self.customers_by_number.get(number)
        if customer is None:
            print("Customer not found.")
        return customer


def read_number(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        print("Please enter a valid number.")
        return None


def main():
    service = CustomerService()
    menu = """
=== Addis Bank Customer Service Simulator ===
1. Register new customer
2. Make a transaction (deposit/withdraw)
3. Undo last transaction
4. Search customer by account number
5. Exit
"""
    while True:
        print(menu)
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            name = input("Customer name: ").strip()
            balance = read_number("Opening balance: ") or 0
            service.register_customer(name, balance)

        elif choice == "2":
            number = int(read_number("Account number: ") or -1)
            customer = service.find_customer(number)
            if customer:
                kind = input("Transaction type (deposit/withdraw): ").strip().lower()
                amount = read_number("Amount: ")
                if kind in ("deposit", "withdraw") and amount is not None:
                    customer.make_transaction(kind, amount)
                else:
                    print("Please enter 'deposit' or 'withdraw' with a valid amount.")

        elif choice == "3":
            number = int(read_number("Account number: ") or -1)
            customer = service.find_customer(number)
            if customer:
                customer.undo_last_transaction()

        elif choice == "4":
            number = int(read_number("Account number: ") or -1)
            customer = service.find_customer(number)
            if customer:
                print(customer)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid option, please choose 1-5.")


if __name__ == "__main__":
    try:
        main()
    except EOFError:
        print("\nNo more input - exiting.")
