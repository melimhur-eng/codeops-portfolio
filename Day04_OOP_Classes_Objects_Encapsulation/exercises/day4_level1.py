"""
Day 4 - Level 1: Basic
Covers: 1. Person class, 2. Rectangle class, 3. Account class (basic)
"""


# ---------------------------------------------------------------------------
# 1. Simple Class - Person
# ---------------------------------------------------------------------------
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hi, my name is {self.name} and I am {self.age} years old.")


# ---------------------------------------------------------------------------
# 2. Rectangle Class
# ---------------------------------------------------------------------------
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)


# ---------------------------------------------------------------------------
# 3. Bank Account (Basic)
# ---------------------------------------------------------------------------
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited {amount} ETB. New balance: {self.balance} ETB")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds.")
            return
        self.balance -= amount
        print(f"Withdrew {amount} ETB. New balance: {self.balance} ETB")


if __name__ == "__main__":
    print("--- Person ---")
    person1 = Person("Almaz", 22)
    person2 = Person("Dawit", 30)
    person1.introduce()
    person2.introduce()

    print("\n--- Rectangle ---")
    rect1 = Rectangle(10, 5)
    rect2 = Rectangle(4, 4)
    print(f"rect1 -> area: {rect1.area()}, perimeter: {rect1.perimeter()}")
    print(f"rect2 -> area: {rect2.area()}, perimeter: {rect2.perimeter()}")

    print("\n--- Account (basic) ---")
    acc = Account("Hanna", 1000)
    acc.deposit(500)
    acc.withdraw(200)
    acc.withdraw(10000)  # should be rejected
