"""
Day 6 - Basic Exercises
Covers: 1. SRP, 2. OCP, 3. LSP, 4. Identify SOLID violations
"""

from abc import ABC, abstractmethod


# ---------------------------------------------------------------------------
# 1. Single Responsibility Principle (SRP)
# ---------------------------------------------------------------------------
# BEFORE (violates SRP - one class, three reasons to change):
#
# class Employee:
#     def calculate_salary(self): ...
#     def save_to_file(self): ...
#     def send_email(self): ...
#
# AFTER: each responsibility gets its own class.
class Employee:
    def __init__(self, name, hours_worked, hourly_rate):
        self.name = name
        self.hours_worked = hours_worked
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.hours_worked * self.hourly_rate


class EmployeeRepository:
    def save(self, employee):
        print(f"Saving {employee.name}'s record to file...")


class EmployeeNotifier:
    def send_payslip_email(self, employee):
        print(f"Emailing payslip to {employee.name}...")


# ---------------------------------------------------------------------------
# 2. Open/Closed Principle (OCP)
# ---------------------------------------------------------------------------
# BEFORE (violates OCP - must edit this function for every new type):
def calculate_bonus_bad(employee_type):
    if employee_type == "manager":
        return 5000
    elif employee_type == "developer":
        return 3000
    return 0


# AFTER: new employee types extend the system instead of editing it.
class Bonus(ABC):
    @abstractmethod
    def amount(self):
        ...


class ManagerBonus(Bonus):
    def amount(self):
        return 5000


class DeveloperBonus(Bonus):
    def amount(self):
        return 3000


class InternBonus(Bonus):  # adding a new type needs no changes elsewhere
    def amount(self):
        return 500


# ---------------------------------------------------------------------------
# 3. Liskov Substitution Principle (LSP)
# ---------------------------------------------------------------------------
# BEFORE (violates LSP): Penguin.fly() raises, breaking any code that
# expects every Bird to fly.
class Bird:
    pass


class FlyingBird(Bird):
    def fly(self):
        print("Flying high!")


class Penguin(Bird):  # penguins simply don't get a fly() method
    def swim(self):
        print("Swimming instead of flying.")


def make_bird_fly(bird):
    if isinstance(bird, FlyingBird):
        bird.fly()
    else:
        print("This bird can't fly, but that's fine.")


# ---------------------------------------------------------------------------
# 4. Identify SOLID Violations
# ---------------------------------------------------------------------------
# class Account:
#     def __init__(self):
#         self.notifier = EmailNotifier()   # <- creates its own dependency
#         ...
#     def withdraw(self, amount):
#         ...
#         self.notifier.send_email(...)     # <- notification logic
#         self.save_to_db(...)              # <- persistence logic
#
# Violations:
# - SRP: Account has three reasons to change (balance logic, notifying,
#   and persistence all live in one class).
# - DIP: Account creates a concrete EmailNotifier itself instead of
#   depending on a Notifier abstraction that is injected in.


if __name__ == "__main__":
    print("--- 1. SRP ---")
    emp = Employee("Selam", hours_worked=160, hourly_rate=50)
    print(f"Salary: {emp.calculate_salary()} ETB")
    EmployeeRepository().save(emp)
    EmployeeNotifier().send_payslip_email(emp)

    print("\n--- 2. OCP ---")
    for bonus in (ManagerBonus(), DeveloperBonus(), InternBonus()):
        print(f"{bonus.__class__.__name__}: {bonus.amount()} ETB")

    print("\n--- 3. LSP ---")
    make_bird_fly(FlyingBird())
    make_bird_fly(Penguin())

    print("\n--- 4. See the comment block above for the written answer ---")
