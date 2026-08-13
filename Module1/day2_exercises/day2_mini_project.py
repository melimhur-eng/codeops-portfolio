
# Day 2 Mini Project

# Personal Finance Tracker

balance = 0


def add_income(balance):

    income = float(input("Enter income amount: "))
    balance += income

    print("Income added successfully.")

    return balance


def add_expense(balance):

    expense = float(input("Enter expense amount: "))

    if expense > balance:
        print("Not enough balance.")
    else:
        balance -= expense
        print("Expense added successfully.")

    return balance


def show_balance(balance):

    print(f"\nCurrent Balance: {balance:.2f}")


while True:

    print("\n===== Personal Finance Tracker =====")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. Show Balance")
    print("4. Exit")

    try:
        choice = int(input("Choose an option: "))

        if choice == 1:
            balance = add_income(balance)

        elif choice == 2:
            balance = add_expense(balance)

        elif choice == 3:
            show_balance(balance)

        elif choice == 4:
            print("\nProgram Closed.")
            print(f"Final Balance: {balance:.2f}")
            break

        else:
            print("Invalid option.")

    except ValueError:
        print("Please enter a valid number.")