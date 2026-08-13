"""
Day 7 - Basic Exercises
Covers: 1. Big-O Notation, 2. Compare Complexities, 3. Arrays/Lists, 4. Hashmaps
"""

# ---------------------------------------------------------------------------
# 1. Big-O Notation
# ---------------------------------------------------------------------------
# - Accessing an element in a Python list by index:  O(1)
#   (the position is the address, Python jumps straight to it)
# - Searching for an element in a list using `in`:    O(n)
#   (in the worst case every item must be checked)
# - Inserting at the beginning of a list:             O(n)
#   (every existing item has to shift over by one)
# - Dictionary lookup by key:                         O(1) on average
#   (a hash function turns the key into an address)


# ---------------------------------------------------------------------------
# 2. Compare Complexities
# ---------------------------------------------------------------------------
def rank_complexities():
    # Fastest to slowest for a large n (n = 1,000,000)
    order = ["O(1)", "O(log n)", "O(n)", "O(n^2)"]
    print(" < ".join(order))


# ---------------------------------------------------------------------------
# 3. Arrays / Lists
# ---------------------------------------------------------------------------
def demo_list_operations():
    students = [
        "Almaz", "Dawit", "Hanna", "Bereket", "Selam",
        "Kebede", "Marta", "Yonas", "Rahel", "Tesfaye",
    ]

    print(f"All students: {students}")
    print(f"Accessing by index (students[3]): {students[3]}")  # O(1)

    students.append("Abebe")  # O(1) amortised - adds to the end
    print(f"After adding at the end: {students}")

    students.insert(0, "Frehiwot")  # O(n) - every item shifts right
    print(f"After inserting at position 0: {students}")


# ---------------------------------------------------------------------------
# 4. Hashmaps (Dictionaries)
# ---------------------------------------------------------------------------
def demo_dict_operations():
    student_grades = {
        "Almaz": 90,
        "Dawit": 85,
        "Hanna": 78,
        "Bereket": 92,
        "Selam": 88,
    }

    print(f"Starting grades: {student_grades}")

    student_grades["Kebede"] = 75  # O(1) - add a new student
    print(f"After adding Kebede: {student_grades}")

    student_grades["Hanna"] = 82  # O(1) - update an existing grade
    print(f"After updating Hanna's grade: {student_grades}")

    exists = "Selam" in student_grades  # O(1) - fast membership check
    print(f"Does Selam exist? {exists}")
    print(f"Does Zeynu exist? {'Zeynu' in student_grades}")


if __name__ == "__main__":
    print("--- 2. Compare complexities ---")
    rank_complexities()

    print("\n--- 3. Arrays / Lists ---")
    demo_list_operations()

    print("\n--- 4. Hashmaps ---")
    demo_dict_operations()
