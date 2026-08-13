"""
Day 4 - Level 2: Intermediate
Covers: 4. Student class, 5. Product class, 6. Encapsulation practice (Account)
"""


# ---------------------------------------------------------------------------
# 4. Student Class
# ---------------------------------------------------------------------------
class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade)

    def average_grade(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)


# ---------------------------------------------------------------------------
# 5. Product Class
# ---------------------------------------------------------------------------
class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def sell(self, quantity):
        if quantity > self.stock:
            print(f"Cannot sell {quantity} {self.name}(s), only {self.stock} in stock.")
            return
        self.stock -= quantity
        print(f"Sold {quantity} {self.name}(s). Remaining stock: {self.stock}")

    def restock(self, quantity):
        self.stock += quantity
        print(f"Restocked {quantity} {self.name}(s). New stock: {self.stock}")


# ---------------------------------------------------------------------------
# 6. Encapsulation Practice - Account with private balance
# ---------------------------------------------------------------------------
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance  # private attribute

    @property
    def balance(self):
        """Read-only getter for balance."""
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return
        if amount > self.__balance:
            print("Insufficient funds.")
            return
        self.__balance -= amount


if __name__ == "__main__":
    print("--- Student ---")
    student = Student("Selam", "STU-001")
    for grade in [85, 92, 78, 90]:
        student.add_grade(grade)
    print(f"{student.name}'s average grade: {student.average_grade():.2f}")

    print("\n--- Product ---")
    product = Product("Notebook", 45, 100)
    product.sell(30)
    product.restock(10)
    product.sell(1000)  # should be rejected

    print("\n--- Account (private balance) ---")
    acc = Account("Bereket", 500)
    acc.deposit(250)
    acc.withdraw(100)
    print(f"Final balance: {acc.balance} ETB")
    # acc.balance = 999  # would raise AttributeError - balance has no setter
