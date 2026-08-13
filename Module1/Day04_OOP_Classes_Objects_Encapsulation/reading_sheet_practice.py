"""
Day 4 Reading Sheet - Exercises (practice.py)
Source: CodeOps_M1_D04_Reading_Sheet_OOP_Classes_Objects_Encapsulation.pdf

1. Book class
2. Product class
3. Make quantity private
4. Validate quantity (no negative stock)
5. Prove object independence
"""


# 1. Book class ---------------------------------------------------------
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def describe(self):
        print(f"'{self.title}' by {self.author} ({self.pages} pages)")


# 2-4. Product class with a private, validated quantity -----------------
class Product:
    def __init__(self, name, price, quantity=0):
        self.name = name
        self.price = price  # ETB
        self.__quantity = quantity  # private (exercise 3)

    @property
    def quantity(self):
        """Read-only getter for quantity (exercise 3)."""
        return self.__quantity

    def restock(self, n):
        self.__quantity += n

    def sell(self, n):
        # exercise 4: quantity may never go below zero
        if n > self.__quantity:
            print(f"Cannot sell {n} {self.name}(s); only {self.__quantity} left.")
            return
        self.__quantity -= n


if __name__ == "__main__":
    print("--- 1. Book class ---")
    book1 = Book("Fikir Eske Mekabir", "Haddis Alemayehu", 428)
    book2 = Book("Oromay", "Baalu Girma", 372)
    book1.describe()
    book2.describe()

    print("\n--- 2-4. Product with private, validated quantity ---")
    pen = Product("Pen", 15, quantity=20)
    pen.sell(5)
    pen.restock(10)
    pen.sell(1000)  # rejected, quantity would go negative
    print(f"Pen quantity: {pen.quantity}")

    print("\n--- 5. Prove independence ---")
    p1 = Product("Notebook", 45, quantity=10)
    p2 = Product("Eraser", 5, quantity=10)
    p3 = Product("Ruler", 10, quantity=10)
    p1.sell(3)  # only p1 should change
    print(f"p1 quantity: {p1.quantity} (changed)")
    print(f"p2 quantity: {p2.quantity} (unaffected)")
    print(f"p3 quantity: {p3.quantity} (unaffected)")
