"""
Day 7 - Larger Project: Addis Bank, The Account Registry
Source: CodeOps_M1_D07_Reading_Sheet_DSA_Linear_Structures_BigO.pdf

Continues Day 6's bank.py (Account/SavingsAccount/CurrentAccount, BankConfig
Singleton, AccountFactory) and adds an AccountRegistry that stores and finds
many accounts efficiently.

Requirements met here:
- Accounts are stored in a dict keyed by account number -> add()/find() are O(1).
- list_all() returns accounts in insertion order (a list alongside the dict).
- Each account keeps a history stack; every deposit/withdrawal pushes a record.
- undo_last(number) pops the most recent transaction for that account and
  reverses its effect (LIFO, like "undo" in a text editor).
"""


# --- Singleton (from Day 6) -------------------------------------------------
class BankConfig:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.interest_rate = 0.05
            cls._instance.overdraft_limit = 1000
        return cls._instance


# --- Account family, now with a transaction-history stack -------------------
class Account:
    def __init__(self, owner, number, balance=0):
        self.owner = owner
        self.account_number = number
        self._balance = balance
        self.history = []  # stack of ("deposit"/"withdraw", amount) - O(1) push/pop

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self._balance += amount
        self.history.append(("deposit", amount))

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount
        self.history.append(("withdraw", amount))

    def undo_last(self):
        """Pop the most recent transaction (LIFO) and reverse its effect."""
        if not self.history:
            print(f"No transactions to undo for {self.owner}.")
            return
        kind, amount = self.history.pop()
        if kind == "deposit":
            self._balance -= amount
        else:  # "withdraw"
            self._balance += amount
        print(f"Undid {kind} of {amount} ETB for {self.owner}. Balance: {self._balance} ETB")

    def statement(self):
        print(f"{self.owner} | #{self.account_number} | {self._balance:.2f} ETB")


class SavingsAccount(Account):
    def add_interest(self):
        self.deposit(self._balance * BankConfig().interest_rate)


class CurrentAccount(Account):
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self._balance + BankConfig().overdraft_limit:
            raise ValueError("Overdraft limit exceeded")
        self._balance -= amount
        self.history.append(("withdraw", amount))


class AccountFactory:
    @staticmethod
    def create(kind, owner, number, balance=0):
        if kind == "savings":
            return SavingsAccount(owner, number, balance)
        if kind == "current":
            return CurrentAccount(owner, number, balance)
        raise ValueError(f"Unknown account type: {kind}")


# ---------------------------------------------------------------------------
# The Account Registry - efficient storage and lookup
# ---------------------------------------------------------------------------
class AccountRegistry:
    def __init__(self):
        self.by_number = {}  # account_number -> Account   (O(1) find)
        self.order = []      # account_number list, insertion order

    def add(self, account):
        self.by_number[account.account_number] = account  # O(1)
        self.order.append(account.account_number)

    def find(self, number):
        return self.by_number.get(number)  # O(1)

    def list_all(self):
        return [self.by_number[number] for number in self.order]  # O(n)

    def undo_last(self, number):
        account = self.find(number)
        if account is None:
            print("Account not found.")
            return
        account.undo_last()


if __name__ == "__main__":
    registry = AccountRegistry()

    savings = AccountFactory.create("savings", "Almaz", "CBE-5001", 3000)
    current = AccountFactory.create("current", "Dawit", "CBE-5002", 500)
    registry.add(savings)
    registry.add(current)

    print("--- O(1) lookup by account number ---")
    found = registry.find("CBE-5001")
    found.statement()

    print("\n--- Transactions, tracked on each account's history stack ---")
    savings.deposit(1000)
    savings.withdraw(200)
    current.withdraw(800)  # uses the overdraft

    print("\n--- list_all() in insertion order ---")
    for account in registry.list_all():
        account.statement()

    print("\n--- undo_last(): reverse the most recent transaction (LIFO) ---")
    registry.undo_last("CBE-5001")  # undoes the 200 ETB withdrawal
    savings.statement()
