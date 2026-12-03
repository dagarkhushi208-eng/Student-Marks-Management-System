# ------------------------------------------------------
#  STUDENT MARKS MANAGEMENT SYSTEM  (Simple Version)
#  Concepts used: List, Dictionary, Functions
# ------------------------------------------------------

# LIST  -> stores all students
# DICTIONARY -> stores one student's details (roll, name, marks)
students = [
    {"roll": 1, "name": "Aarav", "marks": {"Maths": 85, "Python": 90, "English": 75}},
    {"roll": 2, "name": "Diya",  "marks": {"Maths": 92, "Python": 95, "English": 88}},
]

subjects = ["Maths", "Python", "English"]


# ---------------- FUNCTIONS ----------------

def find_student(roll):
    """Look for a student by roll number."""
    for s in students:
        if s["roll"] == roll:
            return s
    return None


def calculate_percentage(student):
    """Percentage = total marks / (subjects x 100) x 100"""
    total = sum(student["marks"].values())
    return total / len(subjects)


def get_grade(percentage):
    """Give a grade based on percentage."""
    if percentage >= 90:
        return "A+"
    elif percentage >= 75:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 40:
        return "C"
    else:
        return "Fail"


def add_student():
    roll = int(input("Enter roll number: "))
    if find_student(roll):
        print("This roll number already exists!")
        return
    name = input("Enter name: ")
    marks = {}
    for sub in subjects:
        marks[sub] = int(input("Marks in " + sub + ": "))
    students.append({"roll": roll, "name": name, "marks": marks})
    print("Student added!")


def show_all():
    print("\nRoll  Name        Percentage  Grade")
    print("-" * 36)
    for s in students:
        p = calculate_percentage(s)
        print(s["roll"], "    ", s["name"], "    ", round(p, 2), "     ", get_grade(p))


def search_student():
    roll = int(input("Enter roll number to search: "))
    s = find_student(roll)
    if s is None:
        print("Student not found!")
        return
    print("\nName:", s["name"])
    for sub, m in s["marks"].items():
        print(sub, ":", m)
    p = calculate_percentage(s)
    print("Percentage:", round(p, 2), "| Grade:", get_grade(p))


def update_marks():
    roll = int(input("Enter roll number: "))
    s = find_student(roll)
    if s is None:
        print("Student not found!")
        return
    sub = input("Which subject? (Maths/Python/English): ")
    if sub in s["marks"]:
        s["marks"][sub] = int(input("Enter new marks: "))
        print("Marks updated!")
    else:
        print("Invalid subject!")


def delete_student():
    roll = int(input("Enter roll number to delete: "))
    s = find_student(roll)
    if s is None:
        print("Student not found!")
    else:
        students.remove(s)
        print("Student deleted!")


def show_topper():
    if len(students) == 0:
        print("No students yet!")
        return
    topper = students[0]
    for s in students:
        if calculate_percentage(s) > calculate_percentage(topper):
            topper = s
    print("Topper is", topper["name"], "with", round(calculate_percentage(topper), 2), "%")


# ---------------- MAIN MENU ----------------

def main():
    while True:
        print("\n===== STUDENT MARKS MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Show All Students")
        print("3. Search Student")
        print("4. Update Marks")
        print("5. Delete Student")
        print("6. Show Topper")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            show_all()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_marks()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            show_topper()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")


main()