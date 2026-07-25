"""
Day 6 - Mini Project
Clean Addis Bank System

A menu-driven console program demonstrating SOLID principles and three
design patterns working together:

- Singleton  -> BankConfig holds bank-wide rules (interest rate, overdraft limit).
- Factory    -> AccountFactory builds the right account type from user input.
- Observer   -> SMSAlert and AuditLog react to large withdrawals without the
                Account class knowing they exist (Open/Closed + Dependency Inversion).

SOLID in this file:
- S: Account only manages balance; notification and creation live elsewhere.
- O: new account types (see InvestmentAccount) or notifiers extend the system
     without editing Account or AccountFactory's existing branches.
- L: every Account subclass can be used anywhere an Account is expected.
- I: only interest-bearing accounts implement calculate_interest() meaningfully.
- D: Account depends on the Observer abstraction, not concrete alert classes.
"""

from abc import ABC, abstractmethod


# ---------------------------------------------------------------------------
# Singleton: shared, bank-wide configuration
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
# Observer: things that react to account events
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


# ---------------------------------------------------------------------------
# Account hierarchy
# ---------------------------------------------------------------------------
class Account(ABC):
    LARGE_WITHDRAWAL_THRESHOLD = 3000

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
            raise ValueError("Deposit amount must be positive")
        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount
        if amount > self.LARGE_WITHDRAWAL_THRESHOLD:
            self._notify(f"Large withdrawal of {amount} ETB from {self.owner}'s account")

    @abstractmethod
    def calculate_interest(self):
        ...

    @abstractmethod
    def statement(self):
        ...


class SavingsAccount(Account):
    def calculate_interest(self):
        return self._balance * BankConfig().interest_rate

    def statement(self):
        print(f"[Savings] #{self.account_number} {self.owner}: {self._balance:.2f} ETB")


class CurrentAccount(Account):
    def calculate_interest(self):
        return 0  # not interest-bearing

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance + BankConfig().overdraft_limit:
            raise ValueError("Overdraft limit exceeded")
        self._balance -= amount
        if amount > self.LARGE_WITHDRAWAL_THRESHOLD:
            self._notify(f"Large withdrawal of {amount} ETB from {self.owner}'s account")

    def statement(self):
        print(f"[Current] #{self.account_number} {self.owner}: {self._balance:.2f} ETB")


# Bonus: a brand-new account type, added without touching anything above.
class InvestmentAccount(Account):
    def __init__(self, owner, number, balance=0, risk_return=0.12):
        super().__init__(owner, number, balance)
        self.risk_return = risk_return

    def calculate_interest(self):
        return self._balance * self.risk_return

    def statement(self):
        print(f"[Investment] #{self.account_number} {self.owner}: {self._balance:.2f} ETB")


# ---------------------------------------------------------------------------
# Factory: centralised, extensible account creation
# ---------------------------------------------------------------------------
class AccountFactory:
    _types = {
        "savings": SavingsAccount,
        "current": CurrentAccount,
        "investment": InvestmentAccount,
    }

    @classmethod
    def create(cls, kind, owner, number, balance=0):
        account_class = cls._types.get(kind)
        if account_class is None:
            raise ValueError(f"Unknown account type: {kind}. Choose from {list(cls._types)}")
        return account_class(owner, number, balance)


# ---------------------------------------------------------------------------
# The bank itself
# ---------------------------------------------------------------------------
class AddisBank:
    def __init__(self):
        self.accounts = {}
        self.__next_number = 3000

    def open_account(self, kind, owner, balance=0):
        number = self.__next_number
        self.__next_number += 1
        account = AccountFactory.create(kind, owner, number, balance)
        account.subscribe(SMSAlert())
        account.subscribe(AuditLog())
        self.accounts[number] = account
        print(f"{kind.title()} account opened. Number: {number}")
        return number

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

    def apply_interest_to_all(self):
        """New feature added easily, without breaking existing code (OCP)."""
        for account in self.accounts.values():
            interest = account.calculate_interest()
            if interest > 0:
                account.deposit(interest)
        print("Interest applied to every eligible account.")

    def show_all(self):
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
=== Clean Addis Bank System ===
1. Open account (savings / current / investment)
2. Deposit
3. Withdraw
4. Apply interest to all accounts
5. Show all accounts
6. Exit
"""
    while True:
        print(menu)
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            kind = input("Account type (savings/current/investment): ").strip().lower()
            owner = input("Owner name: ").strip()
            balance = read_number("Opening balance: ") or 0
            try:
                bank.open_account(kind, owner, balance)
            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "2":
            number = int(read_number("Account number: ") or -1)
            amount = read_number("Deposit amount: ")
            if amount is not None:
                try:
                    bank.deposit(number, amount)
                except ValueError as error:
                    print(f"Error: {error}")

        elif choice == "3":
            number = int(read_number("Account number: ") or -1)
            amount = read_number("Withdraw amount: ")
            if amount is not None:
                try:
                    bank.withdraw(number, amount)
                except ValueError as error:
                    print(f"Error: {error}")

        elif choice == "4":
            bank.apply_interest_to_all()

        elif choice == "5":
            bank.show_all()

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid option, please choose 1-6.")


if __name__ == "__main__":
    try:
        main()
    except EOFError:
        print("\nNo more input - exiting.")
