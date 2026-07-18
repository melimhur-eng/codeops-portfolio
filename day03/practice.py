
# Exercise 1: Unique Cities

cities = [
    "Addis Ababa", "Mekelle", "Adama",
    "Addis Ababa", "Hawassa", "Mekelle"
]

# Convert list to set to remove duplicates
unique_cities = set(cities)

print("Unique Cities:")
for city in unique_cities:
    print(city)

print("Number of unique cities:", len(unique_cities))

# Exercise 2: Price Report

prices = {
    "Bread": 50, "Milk": 80, "Eggs": 120, 
    "Rice": 300, "Sugar": 150
}

print("\nGrocery Price Report")

for item, price in prices.items():
    print(f"{item}: {price} ETB")


# Exercise 3: Tax Comprehension

prices_list = [100, 250, 400, 80]

prices_with_tax = [
    price * 1.15 
    for price in prices_list
]

print("\nPrices with 15% tax:")
print(prices_with_tax)


# Exercise 4: Cheap Items

cheap_items = [
    price 
    for price in prices_list 
    if price < 200
]

print("\nItems under 200 ETB:")
print(cheap_items)

# Exercise 5: Write and Read File

names = [
    "Almaz",
    "Dawit",
    "Tigist"
]

# Writing names to file
with open("names.txt", "w") as file:
    for name in names:
        file.write(name + "\n")

# Reading names from file
print("\nCustomer Names:")

with open("names.txt", "r") as file:
    for line in file:
        print(line.strip())


# Exercise 6: Safe Division

try:
    number = int(input("\nEnter a number: "))

    result = 1000 / number

    print("Result:", result)

except ValueError:
    print("Please enter a valid number")

except ZeroDivisionError:
    print("Cannot divide by zero")