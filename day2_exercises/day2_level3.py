
# Day 2 - Level 3 Exercises

# 9. Tip Calculator

def calculate_tip(bill, tip_percent):
    return bill * tip_percent / 100


def calculate_total(bill, tip):
    return bill + tip


bill = float(input("Enter bill amount: "))
tip_percent = int(input("Enter tip percentage (10,15,20): "))
people = int(input("Enter number of people: "))

tip = calculate_tip(bill, tip_percent)
total = calculate_total(bill, tip)
each = total / people

print("\n Bill Summary")
print(f"Tip Amount: {tip:.2f}")
print(f"Total Amount: {total:.2f}")
print(f"Each Person Pays: {each:.2f}")

print("\n")


# 10. Quiz Game


def check_answer(user_answer, correct_answer):
    return user_answer.lower() == correct_answer.lower()


def performance(score):
    if score == 5:
        return "Excellent!"
    elif score >= 3:
        return "Good Job!"
    else:
        return "Keep Practicing!"


score = 0

questions = [
    ("Capital city of Ethiopia? ", "addis ababa"),
    ("How many continents are there? ", "7"),
    ("What color is the sky on a clear day? ", "blue"),
    ("5 + 5 = ? ", "10"),
    ("Python is a programming language? (yes/no): ", "yes")
]

for question, answer in questions:
    user = input(question)

    if check_answer(user, answer):
        print("Correct!\n")
        score += 1
    else:
        print("Wrong!\n")

print(f"Final Score: {score}/5")
print(performance(score))

print("\n")

# 11. Function with Default

def calculate_final_price(price, tax_rate=0.15, discount=0):

    tax = price * tax_rate
    final_price = price + tax - discount

    return final_price


print(calculate_final_price(100))
print(calculate_final_price(100, discount=10))
print(calculate_final_price(100, 0.20, 5))