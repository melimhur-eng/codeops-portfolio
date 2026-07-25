"""
Day 6 - Advanced Exercises
Covers: 9. Full SOLID Refactoring, 10. Factory + Observer + Singleton,
        11. Refactoring Challenge (add InvestmentAccount)
"""

from abc import ABC, abstractmethod


# ---------------------------------------------------------------------------
# 9. Full SOLID Refactoring
# ---------------------------------------------------------------------------
# BEFORE - a "god class" that violates SRP, OCP, and DIP all at once:
#
# class Account:
#     def __init__(self, owner, kind, balance):
#         self.owner, self.kind, self.balance = owner, kind, balance
#     def withdraw(self, amount):
#         self.balance -= amount
#         if self.kind == "savings":
#             ...
#         elif self.kind == "current":
#             ...
#         # saves itself to a database
#         # sends its own SMS
#         # hard-codes which notifier to use
#
# AFTER - responsibilities are split; new types extend instead of edit;
# concrete dependencies are injected instead of hard-coded (below).


# ---------------------------------------------------------------------------
# 10. Singleton - BankConfig, one shared source of truth
# ---------------------------------------------------------------------------
class BankConfig:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.interest_rate = 0.05
            cls._instance.overdraft_limit = 1000
        return cls._instance


# ---------------------------------------------------------------------------
# Observer abstraction (behavioural pattern) + SRP: Account only tracks balance
# ---------------------------------------------------------------------------
class Observer(ABC):
    @abstractmethod
    def update(self, event):
        ...


class SMSAlert(Observer):
    def update(self, event):
        print(f"[SMS Alert] {event}")


class AuditLog(Observer):
    def update(self, event):
        print(f"[Audit Log] {event}")


class Account(ABC):
    def __init__(self, owner, number, balance=0):
        self.owner = owner
        self.account_number = number
        self._balance = balance
        self._observers = []

    @property
    def balance(self):
        return self._balance

    def subscribe(self, observer):
        self._observers.append(observer)

    def _notify(self, event):
        for observer in self._observers:
            observer.update(event)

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
        if amount > 3000:
            self._notify(f"Large withdrawal of {amount} ETB from {self.owner}'s account")

    @abstractmethod
    def calculate_interest(self):
        ...


class SavingsAccount(Account):
    def calculate_interest(self):
        return self._balance * BankConfig().interest_rate  # reads shared config


class CurrentAccount(Account):
    def __init__(self, owner, number, balance=0):
        super().__init__(owner, number, balance)

    def calculate_interest(self):
        return 0

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self._balance + BankConfig().overdraft_limit:
            raise ValueError("Overdraft limit exceeded")
        self._balance -= amount
        if amount > 3000:
            self._notify(f"Large withdrawal of {amount} ETB from {self.owner}'s account")


# ---------------------------------------------------------------------------
# 11. Refactoring Challenge - adding InvestmentAccount is a pure extension.
# Thanks to OCP + the Factory, nothing above this line needs to change.
# ---------------------------------------------------------------------------
class InvestmentAccount(Account):
    def __init__(self, owner, number, balance=0, risk_return=0.12):
        super().__init__(owner, number, balance)
        self.risk_return = risk_return

    def calculate_interest(self):
        return self._balance * self.risk_return


class AccountFactory:
    """OCP in practice: register new types here without touching Account."""

    _types = {
        "savings": SavingsAccount,
        "current": CurrentAccount,
        "investment": InvestmentAccount,
    }

    @classmethod
    def create(cls, kind, owner, number, balance=0):
        account_class = cls._types.get(kind)
        if account_class is None:
            raise ValueError(f"Unknown account type: {kind}")
        return account_class(owner, number, balance)


if __name__ == "__main__":
    print("--- 10. Singleton shared config ---")
    config1, config2 = BankConfig(), BankConfig()
    print(f"Same instance? {config1 is config2}")

    print("\n--- 10. Factory builds accounts, Observer reacts to them ---")
    savings = AccountFactory.create("savings", "Almaz", "CBE-3001", 8000)
    savings.subscribe(SMSAlert())
    savings.subscribe(AuditLog())
    savings.withdraw(5000)  # observers fire

    print("\n--- 11. New InvestmentAccount, zero changes above ---")
    investment = AccountFactory.create("investment", "Hanna", "CBE-3002", 20000)
    print(f"Investment growth this year: {investment.calculate_interest():.2f} ETB")
