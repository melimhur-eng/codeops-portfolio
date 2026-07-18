# Pharmacy Inventory Tracker

# Dictionary to store stock
stock = {}

# Read stock from file
try:
    with open("stock.txt", "r") as file:

        for line in file:
            item, quantity = line.strip().split(",")

            stock[item] = int(quantity)


except FileNotFoundError:
    print("Stock file not found. Starting empty inventory.")

# Function to update stock
def adjust_stock(item, amount):

    # If item exists, update quantity
    # If not, create new item with quantity 0

    stock[item] = stock.get(item, 0) + amount

# Display current inventory

print("Pharmacy Inventory")
print("------------------")

for item, quantity in stock.items():
    print(f"{item}: {quantity}")

# Update stock

print("\nUpdating stock...")

adjust_stock("Paracetamol", -5)
adjust_stock("Amoxicillin", 10)
adjust_stock("New Medicine", 7)

# Show low stock items

print("\nLow Stock Items")
print("----------------")

low_stock = [
    item 
    for item, quantity in stock.items()
    if quantity < 10
]

for item in low_stock:
    print(item)

# Save updated stock back to file

with open("stock.txt", "w") as file:

    for item, quantity in stock.items():
        file.write(f"{item},{quantity}\n")


print("\nInventory saved successfully!")