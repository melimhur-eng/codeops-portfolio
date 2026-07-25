# File Reading and Writing

try:

    # Write student data

    with open("students.txt", "w") as file:

        file.write("Almaz,90\n")
        file.write("Dawit,80\n")
        file.write("Tigist,85\n")
        file.write("Hanna,95\n")
        file.write("Samuel,75\n")

    total_score = 0
    count = 0

    # Read file

    with open("students.txt", "r") as file:

        for line in file:

            name, score = line.strip().split(",")

            total_score += int(score)

            count += 1

    average = total_score / count

    print("Average Score:", average)

except FileNotFoundError:

    print("File does not exist")

# Error Handling

try:

    number1 = int(input("Enter first number: "))

    number2 = int(input("Enter second number: "))

    result = number1 / number2

    print("Result:", result)

except ValueError:

    print("Please enter numbers only")

except ZeroDivisionError:

    print("Cannot divide by zero")

finally:

    print("Calculation attempt completed")