# Mini Project: TeleBirr Customer Report

# List of customers
customers = [
    ("Almaz", 1500), ("Dawit", 700), ("Tigist", 200),
    ("Hanna", 1200), ("Samuel", 450)
]


# Function to determine customer tier
def tier(balance):
    if balance >= 1000:
        return "Premium"
    elif balance >= 500:
        return "Standard"
    else:
        return "Basic"


# Variables to count each tier
premium_count = 0
standard_count = 0
basic_count = 0

print("TeleBirr Customer Report")
print("-------------------------")

# Loop through all customers
for customer in customers:
    name = customer[0]
    balance = customer[1]

    customer_tier = tier(balance)

    print(f"Name: {name}")
    print(f"Tier: {customer_tier}")
    print(f"Balance: {balance} ETB")
    print("-------------------------")

    # Count the tiers
    if customer_tier == "Premium":
        premium_count = premium_count + 1
    elif customer_tier == "Standard":
        standard_count = standard_count + 1
    else:
        basic_count = basic_count + 1


# Print summary
print("Summary")
print("-------")
print(f"Premium Customers: {premium_count}")
print(f"Standard Customers: {standard_count}")
print(f"Basic Customers: {basic_count}")

