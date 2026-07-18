# Inventory Manager

inventory = {}

def add_product():

    name = input("Product name: ")

    quantity = int(input("Quantity: "))

    inventory[name] = quantity

    print("Product added")

def update_quantity():

    name = input("Product name: ")

    quantity = int(input("New quantity: "))

    if name in inventory:

        inventory[name] = quantity

    else:

        print("Product not found")

def view_products():

    print("\nInventory")

    for product, quantity in inventory.items():

        print(product, ":", quantity)

def save_file():

    with open("inventory.txt","w") as file:

        for product, quantity in inventory.items():

            file.write(f"{product},{quantity}\n")

    print("Saved successfully")

def load_file():

    try:

        with open("inventory.txt","r") as file:

            for line in file:

                product, quantity = line.strip().split(",")

                inventory[product] = int(quantity)

        print("Loaded successfully")

    except FileNotFoundError:

        print("No inventory file found")

while True:

    print("\n1. Add Product")
    print("2. Update Quantity")
    print("3. View Products")
    print("4. Save File")
    print("5. Load File")
    print("6. Exit")

    choice = input("Choose option: ")

    if choice == "1":

        add_product()

    elif choice == "2":

        update_quantity()

    elif choice == "3":

        view_products()

    elif choice == "4":

        save_file()

    elif choice == "5":

        load_file()

    elif choice == "6":

        print("Goodbye!")

        break

    else:

        print("Invalid option")