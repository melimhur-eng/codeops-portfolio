# Day 3 Level 1: Collections

# 1. Lists & Tuples

# Create a list of favorite foods
favorite_foods = [
    "Pizza", "Burger", "Pasta", "Shiro", "Doro Wot", "Injera"
]

print("Favorite Foods:")
print(favorite_foods)

# Create a list of cities
cities = [
    "Addis Ababa", "Mekelle", "Adama", "Hawassa", "Bahir Dar"
]

# Print first and last city
print("\nFirst city:", cities[0])
print("Last city:", cities[-1])

# Add a new city
cities.append("Gondar")

print("After adding city:")
print(cities)

# Remove second city
cities.pop(1)

print("After removing second city:")
print(cities)

# Tuple of Ethiopia coordinates
ethiopia_coordinates = (9.145, 40.489)

# Unpacking tuple
latitude, longitude = ethiopia_coordinates

print("\nEthiopia Coordinates:")
print("Latitude:", latitude)
print("Longitude:", longitude)


# 2. Dictionaries

student = {
    "name": "Almaz",
    "age": 24,
    "grade": "A",
    "city": "Addis Ababa",
    "department": "Computer Science"
}

print("\nStudent Information")

print("Name:", student["name"])
print("Department:", student["department"])
print("Grade:", student["grade"])

# Add phone number

student["phone"] = "0987654321"

# Update grade

student["grade"] = "A+"

print(student)

# 3. Sets

names = [
    "Almaz", "Dawit", "Tigist", "Almaz", "Dawit"
]

# Remove duplicates
unique_names = set(names)

print("\nUnique Names:")
print(unique_names)

# Add new name

unique_names.add("Hanna")
print(unique_names)