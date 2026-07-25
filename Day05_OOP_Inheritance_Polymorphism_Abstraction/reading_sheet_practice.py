"""
Day 5 Reading Sheet - Exercises (practice.py)
Source: CodeOps_M1_D05_Reading_Sheet_OOP_Inheritance_Polymorphism_Abstraction.pdf

1. Vehicle hierarchy (Vehicle -> Car, Truck)
2. Use super() (Truck's capacity)
3. Override describe() in Truck
4. Polymorphism over a list of vehicles
5. Abstract method wheels()
"""

from abc import ABC, abstractmethod


# 1, 5. Vehicle is now an abstract base class with an abstract wheels() ----
class Vehicle(ABC):
    def __init__(self, make, model):
        self.make = make
        self.model = model

    def describe(self):
        print(f"{self.make} {self.model} has {self.wheels()} wheels")

    @abstractmethod
    def wheels(self):
        ...


class Car(Vehicle):
    def wheels(self):
        return 4


# 2, 3. Truck uses super() and overrides describe() ------------------------
class Truck(Vehicle):
    def __init__(self, make, model, capacity):
        super().__init__(make, model)
        self.capacity = capacity

    def wheels(self):
        return 6

    def describe(self):  # override: also mentions capacity
        print(f"{self.make} {self.model} has {self.wheels()} wheels "
              f"and can carry {self.capacity} tons")


if __name__ == "__main__":
    car = Car("Toyota", "Corolla")
    truck = Truck("Isuzu", "FRR", capacity=5)

    print("--- Individual describe() calls ---")
    car.describe()
    truck.describe()

    print("\n--- 4. Polymorphism over a list ---")
    vehicles = [car, truck, Car("Hyundai", "Elantra")]
    for vehicle in vehicles:
        vehicle.describe()

    # Vehicle(...) would raise TypeError - it's abstract and has no wheels()
