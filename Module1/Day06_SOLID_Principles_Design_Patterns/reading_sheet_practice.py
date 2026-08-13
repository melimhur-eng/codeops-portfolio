"""
Day 6 Reading Sheet - Exercises (practice.py)
Source: CodeOps_M1_D06_Reading_Sheet_SOLID_Principles_Design_Patterns.pdf

1. Spot the SRP violation (Report class)
2. Refactor to OCP (shapes)
3. Write a Singleton (AppSettings)
4. Write a Factory (ShapeFactory)
5. Write an Observer pair (NewsAgency)
"""

from abc import ABC, abstractmethod
import math


# ---------------------------------------------------------------------------
# 1. Spot the SRP violation - Report builds, saves, and emails. Split it.
# ---------------------------------------------------------------------------
class Report:
    def __init__(self, title, content):
        self.title = title
        self.content = content

    def build(self):
        return f"=== {self.title} ===\n{self.content}"


class ReportSaver:
    def save(self, report):
        print(f"Saving '{report.title}' to disk...")


class ReportEmailer:
    def email(self, report, address):
        print(f"Emailing '{report.title}' to {address}...")


# ---------------------------------------------------------------------------
# 2. Refactor to OCP - shapes via a small class hierarchy, not if/elif
# ---------------------------------------------------------------------------
class Shape(ABC):
    @abstractmethod
    def area(self):
        ...


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2


class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height


# ---------------------------------------------------------------------------
# 3. Write a Singleton - AppSettings
# ---------------------------------------------------------------------------
class AppSettings:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.currency = "ETB"
        return cls._instance


# ---------------------------------------------------------------------------
# 4. Write a Factory - ShapeFactory
# ---------------------------------------------------------------------------
class ShapeFactory:
    @staticmethod
    def create(kind, *args):
        shapes = {"circle": Circle, "square": Square, "triangle": Triangle}
        shape_class = shapes.get(kind)
        if shape_class is None:
            raise ValueError(f"Unknown shape: {kind}")
        return shape_class(*args)


# ---------------------------------------------------------------------------
# 5. Write an Observer pair - NewsAgency + two subscribers
# ---------------------------------------------------------------------------
class NewsAgency:
    def __init__(self):
        self._subscribers = []

    def subscribe(self, subscriber):
        self._subscribers.append(subscriber)

    def publish(self, headline):
        for subscriber in self._subscribers:
            subscriber.notify(headline)


class EmailSubscriber:
    def notify(self, headline):
        print(f"[Email] Breaking news: {headline}")


class AppSubscriber:
    def notify(self, headline):
        print(f"[App Notification] {headline}")


if __name__ == "__main__":
    print("--- 1. SRP: Report split into three classes ---")
    report = Report("Monthly Sales", "Sales rose 12% this month.")
    print(report.build())
    ReportSaver().save(report)
    ReportEmailer().email(report, "manager@addisbank.et")

    print("\n--- 2. OCP: shape hierarchy, one method, no if/elif ---")
    for shape in (Circle(3), Square(4), Triangle(6, 4)):
        print(f"{shape.__class__.__name__} area: {shape.area():.2f}")

    print("\n--- 3. Singleton ---")
    print(f"Same instance? {AppSettings() is AppSettings()}")
    print(f"Currency: {AppSettings().currency}")

    print("\n--- 4. Factory ---")
    circle = ShapeFactory.create("circle", 5)
    print(f"Factory-made circle area: {circle.area():.2f}")

    print("\n--- 5. Observer ---")
    agency = NewsAgency()
    agency.subscribe(EmailSubscriber())
    agency.subscribe(AppSubscriber())
    agency.publish("CodeOps students graduate Module 1!")
