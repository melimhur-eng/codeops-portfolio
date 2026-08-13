"""
Day 5 - Mini Project
Addis Bank System - Version 2

A menu-driven program that supports Savings and Current accounts, built on
an abstract Account base class (abstraction) and two subclasses (inheritance).

Bonus: FixedDepositAccount inherits from SavingsAccount.
"""

from abc import ABC, abstractmethod


class Account(ABC):
    def __init__(self, owner, account_number, balance=0):
        self.owner = owner
        self.account_number = account_number
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount

    @abstractmethod
    def calculate_interest(self):
        ...

    @abstractmethod
    def statement(self):
        ...


class SavingsAccount(Account):
    def __init__(self, owner, account_number, balance=0, interest_rate=0.05):
        super().__init__(owner, account_number, balance)
        self.interest_rate = interest_rate

    def calculate_interest(self):
        return self._balance * self.interest_rate

    def apply_interest(self):
        self.deposit(self.calculate_interest())

    def statement(self):
        print(f"[Savings] #{self.account_number} {self.owner}: "
              f"{self._balance:.2f} ETB (rate {self.interest_rate:.0%})")


class CurrentAccount(Account):
    def __init__(self, owner, account_number, balance=0, overdraft_limit=1000):
        super().__init__(owner, account_number, balance)
        self.overdraft_limit = overdraft_limit

    def calculate_interest(self):
        return 0

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self._balance + self.overdraft_limit:
            raise ValueError("Overdraft limit exceeded")
        self._balance -= amount

    def statement(self):
        print(f"[Current] #{self.account_number} {self.owner}: "
              f"{self._balance:.2f} ETB (overdraft limit {self.overdraft_limit} ETB)")


# Bonus challenge: FixedDepositAccount inherits from SavingsAccount
class FixedDepositAccount(SavingsAccount):
    def __init__(self, owner, account_number, balance=0, interest_rate=0.09, term_months=12):
        super().__init__(owner, account_number, balance, interest_rate)
        self.term_months = term_months

    def statement(self):
        print(f"[Fixed Deposit] #{self.account_number} {self.owner}: "
              f"{self._balance:.2f} ETB (rate {self.interest_rate:.0%}, {self.term_months} months)")


class AddisBank:
    def __init__(self):
        self.accounts = {}
        self.__next_number = 2000

    def _new_number(self):
        number = self.__next_number
        self.__next_number += 1
        return number

    def create_savings(self, owner, balance=0, rate=0.05):
        number = self._new_number()
        self.accounts[number] = SavingsAccount(owner, number, balance, rate)
        print(f"Savings account created. Number: {number}")

    def create_current(self, owner, balance=0, overdraft=1000):
        number = self._new_number()
        self.accounts[number] = CurrentAccount(owner, number, balance, overdraft)
        print(f"Current account created. Number: {number}")

    def deposit(self, number, amount):
        account = self.accounts.get(number)
        if not account:
            print("Account not found.")
            return
        account.deposit(amount)
        print(f"New balance: {account.balance:.2f} ETB")

    def withdraw(self, number, amount):
        account = self.accounts.get(number)
        if not account:
            print("Account not found.")
            return
        account.withdraw(amount)
        print(f"New balance: {account.balance:.2f} ETB")

    def show_statement(self, number):
        account = self.accounts.get(number)
        if not account:
            print("Account not found.")
            return
        account.statement()

    def apply_interest_to_savings(self):
        for account in self.accounts.values():
            if isinstance(account, SavingsAccount):
                account.apply_interest()
        print("Interest applied to all savings accounts.")

    def show_all_accounts(self):
        # Polymorphism: every account type prints its own statement() version.
        for account in self.accounts.values():
            account.statement()


def read_number(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        print("Please enter a valid number.")
        return None


def main():
    bank = AddisBank()
    menu = """
=== Addis Bank System (V2) ===
1. Create Savings Account
2. Create Current Account
3. Deposit
4. Withdraw
5. Show statement
6. Apply interest to all savings accounts
7. Show all accounts (polymorphism)
8. Exit
"""
    while True:
        print(menu)
        choice = input("Choose an option (1-8): ").strip()

        if choice == "1":
            owner = input("Owner name: ").strip()
            balance = read_number("Opening balance: ") or 0
            bank.create_savings(owner, balance)

        elif choice == "2":
            owner = input("Owner name: ").strip()
            balance = read_number("Opening balance: ") or 0
            bank.create_current(owner, balance)

        elif choice == "3":
            number = int(read_number("Account number: ") or -1)
            amount = read_number("Deposit amount: ")
            if amount is not None:
                bank.deposit(number, amount)

        elif choice == "4":
            number = int(read_number("Account number: ") or -1)
            amount = read_number("Withdraw amount: ")
            if amount is not None:
                bank.withdraw(number, amount)

        elif choice == "5":
            number = int(read_number("Account number: ") or -1)
            bank.show_statement(number)

        elif choice == "6":
            bank.apply_interest_to_savings()

        elif choice == "7":
            bank.show_all_accounts()

        elif choice == "8":
            print("Goodbye!")
            break

        else:
            print("Invalid option, please choose 1-8.")


if __name__ == "__main__":
    try:
        main()
    except EOFError:
        print("\nNo more input - exiting.")
