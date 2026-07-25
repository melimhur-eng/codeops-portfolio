"""
Day 6 - Intermediate Exercises
Covers: 1. SRP + DIP, 2. Factory Pattern, 3. Observer Pattern, 4. ISP
"""

from abc import ABC, abstractmethod


# ---------------------------------------------------------------------------
# 4. Interface Segregation (ISP) - a small, focused interface
# ---------------------------------------------------------------------------
class InterestBearing(ABC):
    @abstractmethod
    def calculate_interest(self):
        ...


# ---------------------------------------------------------------------------
# 1. SRP + DIP - Account only does account-related logic.
#    Persistence and notification are separate, and injected in (DIP).
# ---------------------------------------------------------------------------
class Account:
    def __init__(self, owner, number, balance=0):
        self.owner = owner
        self.account_number = number
        self._balance = balance
        self._observers = []  # used by exercise 3 (Observer)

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
        # exercise 3: notify observers for big withdrawals
        if amount > 3000:
            self._notify(f"Large withdrawal of {amount} ETB from {self.owner}'s account")


class SavingsAccount(Account, InterestBearing):
    def __init__(self, owner, number, balance=0, rate=0.05):
        super().__init__(owner, number, balance)
        self.rate = rate

    def calculate_interest(self):
        return self._balance * self.rate


# CurrentAccount is NOT forced to implement calculate_interest() (ISP in action).
class CurrentAccount(Account):
    def __init__(self, owner, number, balance=0, overdraft=1000):
        super().__init__(owner, number, balance)
        self.overdraft = overdraft

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self._balance + self.overdraft:
            raise ValueError("Overdraft limit exceeded")
        self._balance -= amount
        if amount > 3000:
            self._notify(f"Large withdrawal of {amount} ETB from {self.owner}'s account")


class FixedDepositAccount(SavingsAccount):
    def __init__(self, owner, number, balance=0, rate=0.09, term_months=12):
        super().__init__(owner, number, balance, rate)
        self.term_months = term_months


# DIP: persistence and notification are abstractions Account never sees.
class Notifier(ABC):
    @abstractmethod
    def send(self, message):
        ...


class EmailNotifier(Notifier):
    def send(self, message):
        print(f"[Email] {message}")


class Repository(ABC):
    @abstractmethod
    def save(self, account):
        ...


class InMemoryAccountRepository(Repository):
    def save(self, account):
        print(f"[Repository] Saved account #{account.account_number}")


# ---------------------------------------------------------------------------
# 2. Factory Pattern
# ---------------------------------------------------------------------------
class AccountFactory:
    @staticmethod
    def create(kind, owner, number, balance=0):
        if kind == "savings":
            return SavingsAccount(owner, number, balance)
        if kind == "current":
            return CurrentAccount(owner, number, balance)
        if kind == "fixed":
            return FixedDepositAccount(owner, number, balance)
        raise ValueError(f"Unknown account type: {kind}")


# ---------------------------------------------------------------------------
# 3. Observer Pattern - SMSAlert and AuditLog react to big withdrawals
# ---------------------------------------------------------------------------
class SMSAlert:
    def update(self, event):
        print(f"[SMS Alert] {event}")


class AuditLog:
    def update(self, event):
        print(f"[Audit Log] {event}")


if __name__ == "__main__":
    print("--- 1. SRP + DIP: inject persistence and notification ---")
    repo = InMemoryAccountRepository()
    notifier = EmailNotifier()
    acc = Account("Bereket", "CBE-2001", 1000)
    repo.save(acc)
    notifier.send(f"Welcome, {acc.owner}!")

    print("\n--- 2. Factory Pattern ---")
    savings = AccountFactory.create("savings", "Almaz", "CBE-2002", 5000)
    current = AccountFactory.create("current", "Dawit", "CBE-2003", 800)
    fixed = AccountFactory.create("fixed", "Hanna", "CBE-2004", 10000)
    print(type(savings).__name__, type(current).__name__, type(fixed).__name__)

    print("\n--- 3. Observer Pattern ---")
    savings.subscribe(SMSAlert())
    savings.subscribe(AuditLog())
    savings.withdraw(4000)  # both observers fire (amount > 3000)

    print("\n--- 4. ISP: only SavingsAccount is InterestBearing ---")
    print(f"Savings interest: {savings.calculate_interest():.2f} ETB")
    print(f"isinstance(current, InterestBearing) -> {isinstance(current, InterestBearing)}")
