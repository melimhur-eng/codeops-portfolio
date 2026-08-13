# Day 2 - Level 1 Exercises


# 1. Variables & Data Types

full_name = "Melat Mehari"
age = 25
height = 1.65
is_student = True
favorite_food = "Pizza"

print("===== Personal Information =====")
print(f"My name is {full_name}.")
print(f"I am {age} years old.")
print(f"My height is {height} meters.")
print(f"Student Status: {is_student}")
print(f"My favorite food is {favorite_food}.")

print("\n")

# 2. Arithmetic Operations

print("Arithmetic Calculator")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print(f"\nResults for {num1} and {num2}")
print(f"Sum = {num1 + num2}")
print(f"Difference = {num1 - num2}")
print(f"Product = {num1 * num2}")
print(f"Division = {num1 / num2}")
print(f"Floor Division = {num1 // num2}")
print(f"Remainder = {num1 % num2}")

print("\n")


# 3. Type Conversion


birth_year = int(input("Enter your birth year: "))

current_year = 2026
user_age = current_year - birth_year

print(f"You are {user_age} years old.")

print("\n")
 
# 4. Simple Decision

score = int(input("Enter your score (0-100): "))

if score >= 50:
    print("Pass")
else:
    print("Fail")