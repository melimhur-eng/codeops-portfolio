"""
Day 5 - Level 2: Intermediate
Covers: 4. Method Overriding, 5. Polymorphism Practice, 6. Abstract Base Class
"""

from abc import ABC, abstractmethod


# ---------------------------------------------------------------------------
# 6. Abstract Base Class - Account is now abstract
# ---------------------------------------------------------------------------
class Account(ABC):
    def __init__(self, owner, balance=0):
        self.owner = owner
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
        print(f"{self.owner}: {self._balance:.2f} ETB")

    @abstractmethod
    def calculate_interest(self):
        """Every concrete account type must define how it earns interest."""
        ...


# ---------------------------------------------------------------------------
# 4. Method Overriding
# ---------------------------------------------------------------------------
class SavingsAccount(Account):
    def __init__(self, owner, balance=0, interest_rate=0.05):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def calculate_interest(self):
        return self._balance * self.interest_rate

    def statement(self):  # override
        print(f"[Savings] {self.owner}: {self._balance:.2f} ETB (rate: {self.interest_rate:.0%})")


class CurrentAccount(Account):
    def __init__(self, owner, balance=0, overdraft_limit=1000):
        super().__init__(owner, balance)
        self.overdraft_limit = overdraft_limit

    def calculate_interest(self):
        return 0  # current accounts earn no interest

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self._balance + self.overdraft_limit:
            raise ValueError("Overdraft limit exceeded")
        self._balance -= amount

    def statement(self):  # override
        print(f"[Current] {self.owner}: {self._balance:.2f} ETB (overdraft limit: {self.overdraft_limit} ETB)")


if __name__ == "__main__":
    # Account() would raise: TypeError - can't instantiate an abstract class
    savings = SavingsAccount("Almaz", 1500, interest_rate=0.05)
    current = CurrentAccount("Dawit", 800, overdraft_limit=500)

    print("--- 4. Overridden statements ---")
    savings.statement()
    current.statement()

    print("\n--- 5. Polymorphism practice ---")
    accounts = [savings, current]
    for acc in accounts:
        acc.statement()
        acc.deposit(100)
        acc.statement()

    print("\n--- 6. Abstract method in action ---")
    for acc in accounts:
        print(f"{acc.owner} earns {acc.calculate_interest():.2f} ETB interest")
