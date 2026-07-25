"""
Day 4 - Mini Project (Capstone)
Addis Bank Account System (Version 1)

A menu-driven console program that manages BankAccount objects, all stored
in a dictionary keyed by account number.

Bonus: a SavingsAccount class that inherits from BankAccount (this is what
Day 5 will build on).
"""


class BankAccount:
    def __init__(self, owner, account_number, balance=0):
        self.owner = owner
        self.account_number = account_number
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.__balance:
            raise ValueError("Insufficient funds.")
        self.__balance -= amount

    def statement(self):
        print(f"Account #{self.account_number} | Owner: {self.owner} | Balance: {self.balance} ETB")


# Bonus challenge: prepares the ground for Day 5's inheritance work.
class SavingsAccount(BankAccount):
    def __init__(self, owner, account_number, balance=0, interest_rate=0.05):
        super().__init__(owner, account_number, balance)
        self.interest_rate = interest_rate


class AddisBank:
    """Keeps every account in a dictionary: account_number -> BankAccount."""

    def __init__(self):
        self.accounts = {}
        self.__next_number = 1000

    def create_account(self, owner, opening_balance=0):
        number = self.__next_number
        self.__next_number += 1
        self.accounts[number] = BankAccount(owner, number, opening_balance)
        print(f"Account created! Account number: {number}")
        return number

    def get_account(self, number):
        account = self.accounts.get(number)
        if account is None:
            print("Account not found.")
        return account

    def deposit(self, number, amount):
        account = self.get_account(number)
        if account is None:
            return
        try:
            account.deposit(amount)
            print(f"Deposited {amount} ETB. New balance: {account.balance} ETB")
        except ValueError as error:
            print(f"Error: {error}")

    def withdraw(self, number, amount):
        account = self.get_account(number)
        if account is None:
            return
        try:
            account.withdraw(amount)
            print(f"Withdrew {amount} ETB. New balance: {account.balance} ETB")
        except ValueError as error:
            print(f"Error: {error}")

    def check_balance(self, number):
        account = self.get_account(number)
        if account:
            print(f"Balance: {account.balance} ETB")

    def view_info(self, number):
        account = self.get_account(number)
        if account:
            account.statement()


def read_number(prompt):
    """Reads a number from the user; returns None on bad input."""
    try:
        return float(input(prompt))
    except ValueError:
        print("Please enter a valid number.")
        return None


def main():
    bank = AddisBank()
    menu = """
=== Addis Bank Account System (V1) ===
1. Create new account
2. Deposit
3. Withdraw
4. Check balance
5. View account info
6. Exit
"""
    while True:
        print(menu)
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            owner = input("Owner name: ").strip()
            balance = read_number("Opening balance (0 if none): ") or 0
            bank.create_account(owner, balance)

        elif choice == "2":
            number = int(read_number("Account number: ") or -1)
            amount = read_number("Deposit amount: ")
            if amount is not None:
                bank.deposit(number, amount)

        elif choice == "3":
            number = int(read_number("Account number: ") or -1)
            amount = read_number("Withdraw amount: ")
            if amount is not None:
                bank.withdraw(number, amount)

        elif choice == "4":
            number = int(read_number("Account number: ") or -1)
            bank.check_balance(number)

        elif choice == "5":
            number = int(read_number("Account number: ") or -1)
            bank.view_info(number)

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid option, please choose 1-6.")


if __name__ == "__main__":
    try:
        main()
    except EOFError:
        # Lets the program exit cleanly when there is no more input
        # (useful when running this file in a non-interactive test).
        print("\nNo more input - exiting.")
