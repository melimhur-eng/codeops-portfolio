
# Day 2 - Level 2 Exercise


# 5. Grade Classifier
                                                                  
score = int(input("Enter your score: "))

if score >= 90:
    print("Excellent")
elif score >= 80:
    print("Very Good")
elif score >= 70:
    print("Good")
elif score >= 50:
    print("Pass")
else:
    print("Fail")

print("\n")

# 6. Number Pattern

print("Numbers from 1 to 20")

for number in range(1, 21):

    if number % 2 == 1:
        print(f"{number} is odd")

    if number % 5 == 0:
        print(f"{number} is divisible by 5")

print("\n")


# 7. While Loop Practice

total = 0

while True:

    number = float(input("Enter a positive number (0 to stop): "))

    if number == 0:
        break

    total += number

print(f"Total Sum = {total}")

print("\n")


# 8. Function Practice


def greet(name):
    print(f"Welcome, {name}!")


def square(number):
    return number * number


def is_even(number):
    return number % 2 == 0


greet("Melat")

print(square(5))

print(is_even(10))