# Exercise 1: temperature label

temperature = int(input("Enter the temperature in °C: "))

if temperature < 15:
    print("cold")
elif temperature <= 28:
    print("warm")
else:
    print("hot")

# Exercise 2: Receipt Loop

print("\nReceipt Numbers")

for number in range(1, 11):
    print(f"Receipt #{number}")

# Exercise 3: Even Numbers

print("\nEven Numbers")

for number in range(1, 21):
    if number % 2 == 0:
        print(number)

# Exercise 4: Discount Function

def apply_discount(price, percent=10):
    discount = price * percent / 100
    final_price = price - discount
    return final_price


print("\nDiscount Function")

print("Price after 10% discount:", apply_discount(1000))
print("Price after 20% discount:", apply_discount(1000, 20))

# Exercise 5: Countdown

print("\nCountdown")

count = 5

while count > 0:
    print(count)
    count = count - 1

print("Liftoff!")