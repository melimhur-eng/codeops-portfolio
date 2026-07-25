"""
Day 4 - Level 3: Advanced
Covers: 7. Full BankAccount with properties, 8. Library System, 9. Car with encapsulation
"""


# ---------------------------------------------------------------------------
# 7. Full Bank Account with Properties
# ---------------------------------------------------------------------------
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("Balance cannot be negative.")
        self.__balance = value

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.__balance:
            raise ValueError("Insufficient funds.")
        self.__balance -= amount

    def transfer(self, to_account, amount):
        self.withdraw(amount)
        to_account.deposit(amount)
        print(f"Transferred {amount} ETB from {self.owner} to {to_account.owner}")


# ---------------------------------------------------------------------------
# 8. Library System
# ---------------------------------------------------------------------------
class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = True


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Added '{book.title}' to the library.")

    def borrow_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                if not book.available:
                    print(f"'{book.title}' is already borrowed.")
                    return
                book.available = False
                print(f"You borrowed '{book.title}'.")
                return
        print("Book not found.")

    def return_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                book.available = True
                print(f"You returned '{book.title}'.")
                return
        print("Book not found.")


# ---------------------------------------------------------------------------
# 9. Car Class with Encapsulation
# ---------------------------------------------------------------------------
class Car:
    def __init__(self, make, model, fuel=50):
        self.make = make
        self.model = model
        self.__speed = 0
        self.__fuel = fuel

    @property
    def speed(self):
        return self.__speed

    @property
    def fuel(self):
        return self.__fuel

    def accelerate(self, amount=10):
        if self.__fuel <= 0:
            print("Out of fuel, cannot accelerate.")
            return
        self.__speed += amount
        self.__fuel = max(0, self.__fuel - 1)
        print(f"{self.make} {self.model} accelerated to {self.__speed} km/h")

    def brake(self, amount=10):
        self.__speed = max(0, self.__speed - amount)
        print(f"{self.make} {self.model} slowed to {self.__speed} km/h")

    def refuel(self, amount):
        self.__fuel += amount
        print(f"{self.make} {self.model} refuelled. Fuel level: {self.__fuel}")


if __name__ == "__main__":
    print("--- Full BankAccount ---")
    acc1 = BankAccount("Almaz", 2000)
    acc2 = BankAccount("Dawit", 300)
    acc1.transfer(acc2, 500)
    print(f"{acc1.owner}: {acc1.balance} ETB | {acc2.owner}: {acc2.balance} ETB")

    print("\n--- Library System ---")
    library = Library()
    book = Book("Things Fall Apart", "Chinua Achebe", "ISBN-001")
    library.add_book(book)
    library.borrow_book("ISBN-001")
    library.borrow_book("ISBN-001")  # already borrowed
    library.return_book("ISBN-001")

    print("\n--- Car ---")
    car = Car("Toyota", "Corolla")
    car.accelerate(30)
    car.brake(10)
    car.refuel(20)
    print(f"Speed: {car.speed}, Fuel: {car.fuel}")
