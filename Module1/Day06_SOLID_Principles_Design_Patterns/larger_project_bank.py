"""
Day 6 - Larger Project: Addis Bank, Refactor with Patterns
Source: CodeOps_M1_D06_Reading_Sheet_SOLID_Principles_Design_Patterns.pdf

Continues Day 5's account family (SavingsAccount / CurrentAccount) and
refactors it with SOLID + three design patterns:

- SRP: notification moves out of Account into separate observer classes;
  Account itself only manages balance.
- Singleton: BankConfig holds the shared interest rate and overdraft limit.
- Factory: AccountFactory creates accounts by type name.
- Observer: Account calls subscribe()/_notify(); SMSAlert and AuditLog react.
"""


# ---------------------------------------------------------------------------
# Singleton - shared bank-wide configuration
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
# Observers - notification logic no longer lives inside Account (SRP)
# ---------------------------------------------------------------------------
class SMSAlert:
    def update(self, event):
        print(f"[SMS Alert] {event}")


class AuditLog:
    def update(self, event):
        print(f"[Audit Log] {event}")


# ---------------------------------------------------------------------------
# Account family - focused purely on balance logic
# ---------------------------------------------------------------------------
class Account:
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

    def statement(self):
        print(f"{self.owner} | #{self.account_number} | {self._balance:.2f} ETB")


class SavingsAccount(Account):
    def add_interest(self):
        # reads the shared rate from the Singleton instead of hard-coding it
        self.deposit(self._balance * BankConfig().interest_rate)

    def statement(self):
        print(f"[Savings] {self.owner} | #{self.account_number} | {self._balance:.2f} ETB "
              f"| rate {BankConfig().interest_rate:.0%}")


class CurrentAccount(Account):
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self._balance + BankConfig().overdraft_limit:
            raise ValueError("Overdraft limit exceeded")
        self._balance -= amount
        if amount > 3000:
            self._notify(f"Large withdrawal of {amount} ETB from {self.owner}'s account")

    def statement(self):
        print(f"[Current] {self.owner} | #{self.account_number} | {self._balance:.2f} ETB "
              f"| overdraft limit {BankConfig().overdraft_limit} ETB")


# ---------------------------------------------------------------------------
# Factory - centralised account creation
# ---------------------------------------------------------------------------
class AccountFactory:
    @staticmethod
    def create(kind, owner, number, balance=0):
        if kind == "savings":
            return SavingsAccount(owner, number, balance)
        if kind == "current":
            return CurrentAccount(owner, number, balance)
        raise ValueError(f"Unknown account type: {kind}")


if __name__ == "__main__":
    print(f"Two BankConfig() calls return the same object? {BankConfig() is BankConfig()}")

    savings = AccountFactory.create("savings", "Almaz", "CBE-4001", 6000)
    current = AccountFactory.create("current", "Dawit", "CBE-4002", 500)

    savings.subscribe(SMSAlert())
    savings.subscribe(AuditLog())
    current.subscribe(SMSAlert())
    current.subscribe(AuditLog())

    print("\n--- Transactions ---")
    savings.withdraw(4000)  # triggers both observers
    savings.add_interest()
    current.withdraw(1200)  # allowed via overdraft, also triggers observers

    print("\n--- Final statements ---")
    for account in (savings, current):
        account.statement()
