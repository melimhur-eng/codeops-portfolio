"""
Day 4 - Larger Project: Addis Bank, Account Class (V1)
Source: CodeOps_M1_D04_Reading_Sheet_OOP_Classes_Objects_Encapsulation.pdf

This is the start of the project that grows across Days 4-7:
  Day 4 -> Account (this file)
  Day 5 -> SavingsAccount / CurrentAccount inherit from Account
  Day 6 -> refactored with SOLID principles + design patterns
  Day 7 -> stored and searched with a dictionary-based registry

Requirements met here:
- Public owner and account_number.
- Private __balance (default 0).
- Read-only @property for balance - no direct edits from outside.
- deposit()/withdraw() reject non-positive amounts and overdrafts.
- statement() prints owner, account number, and balance in ETB.
"""


class Account:
    def __init__(self, owner, number, balance=0):
        self.owner = owner
        self.account_number = number
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self.__balance:
            raise ValueError("Insufficient funds")
        self.__balance -= amount

    def statement(self):
        print(f"{self.owner} | Account #{self.account_number} | Balance: {self.balance} ETB")


if __name__ == "__main__":
    almaz = Account("Almaz Bekele", "CBE-1001", 1500)
    almaz.deposit(500)
    almaz.withdraw(200)
    almaz.statement()

    # check yourself checks
    assert almaz.balance == 1800
    try:
        almaz.balance = 999  # no setter -> should fail
    except AttributeError:
        print("balance is read-only, as expected.")

    try:
        almaz.withdraw(1_000_000)  # overdraft -> should raise
    except ValueError as error:
        print(f"Overdraft correctly blocked: {error}")

    dawit = Account("Dawit Tesfaye", "CBE-1002", 800)
    print(f"\nTwo independent accounts: {almaz.balance} ETB vs {dawit.balance} ETB")
