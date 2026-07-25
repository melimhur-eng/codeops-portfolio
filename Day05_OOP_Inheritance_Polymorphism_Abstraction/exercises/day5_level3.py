"""
Day 5 - Level 3: Advanced
Covers: 7. Full Account Hierarchy - Account (abstract), SavingsAccount,
        CurrentAccount, with proper __init__/super() and @property where useful.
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

    def statement(self):
        print(f"{self.owner} | #{self.account_number} | {self._balance:.2f} ETB")

    @abstractmethod
    def calculate_interest(self):
        ...


class SavingsAccount(Account):
    def __init__(self, owner, account_number, balance=0, interest_rate=0.05):
        super().__init__(owner, account_number, balance)
        self.__interest_rate = interest_rate

    @property
    def interest_rate(self):
        return self.__interest_rate

    @interest_rate.setter
    def interest_rate(self, value):
        if not 0 <= value <= 1:
            raise ValueError("Interest rate must be between 0 and 1")
        self.__interest_rate = value

    def calculate_interest(self):
        return self._balance * self.__interest_rate

    def add_interest(self):
        self.deposit(self.calculate_interest())

    def statement(self):
        print(f"[Savings] {self.owner} | #{self.account_number} | "
              f"{self._balance:.2f} ETB | rate {self.__interest_rate:.0%}")


class CurrentAccount(Account):
    def __init__(self, owner, account_number, balance=0, overdraft_limit=1000):
        super().__init__(owner, account_number, balance)
        self.__overdraft_limit = overdraft_limit

    @property
    def overdraft_limit(self):
        return self.__overdraft_limit

    def calculate_interest(self):
        return 0

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self._balance + self.__overdraft_limit:
            raise ValueError("Overdraft limit exceeded")
        self._balance -= amount

    def statement(self):
        print(f"[Current] {self.owner} | #{self.account_number} | "
              f"{self._balance:.2f} ETB | overdraft limit {self.__overdraft_limit} ETB")


if __name__ == "__main__":
    savings = SavingsAccount("Almaz", "SAV-001", 2000, interest_rate=0.06)
    current = CurrentAccount("Dawit", "CUR-001", 500, overdraft_limit=1000)

    for account in (savings, current):
        account.statement()

    savings.add_interest()
    current.withdraw(1200)  # dips into overdraft

    print("\nAfter transactions:")
    for account in (savings, current):
        account.statement()

    savings.interest_rate = 0.08  # validated setter
    print(f"\nNew savings rate: {savings.interest_rate:.0%}")
