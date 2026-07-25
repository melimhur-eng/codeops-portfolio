"""
Day 5 - Level 1: Basic
Covers: 1. Simple Inheritance (Vehicle/Car/Motorcycle),
        2. SavingsAccount inheritance, 3. CurrentAccount inheritance
"""


# ---------------------------------------------------------------------------
# 1. Simple Inheritance
# ---------------------------------------------------------------------------
class Vehicle:
    def __init__(self, name, model, year):
        self.name = name
        self.model = model
        self.year = year

    def info(self):
        print(f"{self.year} {self.name} {self.model}")


class Car(Vehicle):
    def __init__(self, name, model, year, doors):
        super().__init__(name, model, year)
        self.doors = doors

    def open_trunk(self):
        print(f"{self.name} {self.model}'s trunk is open.")


class Motorcycle(Vehicle):
    def __init__(self, name, model, year, has_sidecar=False):
        super().__init__(name, model, year)
        self.has_sidecar = has_sidecar

    def wheelie(self):
        print(f"{self.name} {self.model} does a wheelie!")


# ---------------------------------------------------------------------------
# Base Account class (from Day 4) used by exercises 2 and 3
# ---------------------------------------------------------------------------
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance  # protected, so child classes can reach it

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


# ---------------------------------------------------------------------------
# 2. SavingsAccount Inheritance
# ---------------------------------------------------------------------------
class SavingsAccount(Account):
    def __init__(self, owner, balance=0, interest_rate=0.05):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self._balance * self.interest_rate
        self.deposit(interest)
        print(f"Added {interest:.2f} ETB interest. New balance: {self._balance:.2f} ETB")


# ---------------------------------------------------------------------------
# 3. CurrentAccount Inheritance (overdraft)
# ---------------------------------------------------------------------------
class CurrentAccount(Account):
    def __init__(self, owner, balance=0, overdraft_limit=1000):
        super().__init__(owner, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self._balance + self.overdraft_limit:
            raise ValueError("Overdraft limit exceeded")
        self._balance -= amount


if __name__ == "__main__":
    print("--- Vehicle hierarchy ---")
    car = Car("Toyota", "Corolla", 2022, doors=4)
    moto = Motorcycle("Honda", "CB500", 2021, has_sidecar=False)
    car.info()
    car.open_trunk()
    moto.info()
    moto.wheelie()

    print("\n--- SavingsAccount ---")
    savings = SavingsAccount("Almaz", 1000, interest_rate=0.1)
    savings.add_interest()

    print("\n--- CurrentAccount (overdraft) ---")
    current = CurrentAccount("Dawit", 200, overdraft_limit=500)
    current.withdraw(600)  # goes negative but within overdraft limit
    print(f"Current account balance: {current.balance} ETB")
