
# Day 3 Level 2: Intermediate

# 4. List Operations

numbers = [10, 25, 40, 15, 60, 30]

print("Numbers greater than 30:")

for number in numbers:
    if number > 30:
        print(number)

# Sort list

numbers.sort()

print("\nSorted numbers:")
print(numbers)

# Sum and average

total = sum(numbers)

average = total / len(numbers)

print("Sum:", total)
print("Average:", average)

# 5. Dictionary Operations

products = {
    "Laptop": 50000,
    "Phone": 20000,
    "Keyboard": 1000,
    "Mouse": 500,
    "Monitor": 8000
}

print("\nProduct List")

for product, price in products.items():
    print(f"{product}: {price} ETB")

# Search product

search = input("\nEnter product name: ")

price = products.get(search, "Product not found")

print("Price:", price)

# 6. List Comprehension

numbers_1_to_20 = [
    number for number in range(1,21)
]

print(numbers_1_to_20)

even_numbers = [
    number for number in range(1,31)
    if number % 2 == 0
]

print("Even numbers:")
print(even_numbers)

odd_numbers = [
    number for number in range(1,11)
    if number % 2 != 0
]

print("Odd numbers:")
print(odd_numbers)