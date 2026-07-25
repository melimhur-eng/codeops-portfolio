"""
Day 5 - Larger Project: Addis Bank, The Account Family
Source: CodeOps_M1_D05_Reading_Sheet_OOP_Inheritance_Polymorphism_Abstraction.pdf

Continues Day 4's Account class (copied in below) and extends it into a
small family: SavingsAccount and CurrentAccount.

Requirements met here:
- SavingsAccount extends Account with a rate and add_interest() that reuses deposit().
- CurrentAccount extends Account with an overdraft limit and an overridden
  withdraw() that allows balances down to the overdraft.
- statement() is overridden in each subclass to label the account type.
- Both subclasses call super().__init__() instead of duplicating setup.
"""


# --- Day 4's Account class, unchanged -------------------------------------
class Account:
    def __init__(self, owner, number, balance=0):
        self.owner = owner
        self.account_number = number
        self._balance = balance  # protected so subclasses can reach it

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
        print(f"{self.owner} | Account #{self.account_number} | Balance: {self._balance} ETB")


# --- New today: the account family -----------------------------------------
class SavingsAccount(Account):
    def __init__(self, owner, number, balance=0, rate=0.05):
        super().__init__(owner, number, balance)
        self.rate = rate

    def add_interest(self):
        self.deposit(self._balance * self.rate)

    def statement(self):  # override: label the account type
        print(f"[Savings] {self.owner} | #{self.account_number} | "
              f"Balance: {self._balance:.2f} ETB | Rate: {self.rate:.0%}")


class CurrentAccount(Account):
    def __init__(self, owner, number, balance=0, overdraft=1000):
        super().__init__(owner, number, balance)
        self.overdraft = overdraft

    def withdraw(self, amount):  # override: allow the overdraft
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self._balance + self.overdraft:
            raise ValueError("Overdraft limit exceeded")
        self._balance -= amount

    def statement(self):  # override: label the account type
        print(f"[Current] {self.owner} | #{self.account_number} | "
              f"Balance: {self._balance:.2f} ETB | Overdraft limit: {self.overdraft} ETB")


if __name__ == "__main__":
    accounts = [
        Account("Hanna", "CBE-1000", 1500),
        SavingsAccount("Almaz", "CBE-1001", 1500, rate=0.06),
        CurrentAccount("Dawit", "CBE-1002", 800, overdraft=500),
    ]

    print("--- One loop, three account types (polymorphism) ---")
    for acc in accounts:
        acc.statement()

    savings = accounts[1]
    savings.add_interest()

    current = accounts[2]
    current.withdraw(1200)  # allowed: within overdraft

    print("\n--- After interest and an overdraft withdrawal ---")
    for acc in accounts:
        acc.statement()
