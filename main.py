import json
import os

DATA_FILE = "students.json"
students = {}


def load_students():
    global students
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            students = json.load(f)


def save_students():
    with open(DATA_FILE, "w") as f:
        json.dump(students, f, indent=2)


def menu():
    print("\n--- Student Grade Manager ---")
    print("1. Add Student")
    print("2. Add Grade")
    print("3. View Students")
    print("4. Calculate Average")
    print("5. Exit")


def add_student():
    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty!")
        return
    if name in students:
        print("Student already exists!")
    else:
        students[name] = []
        save_students()
        print("Student added!")


def add_grade():
    name = input("Enter student name: ").strip()
    if name in students:
        try:
            grade = float(input("Enter grade: "))
            if not (0 <= grade <= 100):
                print("Grade must be between 0 and 100.")
                return
            students[name].append(grade)
            save_students()
            print("Grade added!")
        except ValueError:
            print("Invalid input! Please enter a number.")
    else:
        print("Student not found!")


def view_students():
    if not students:
        print("No students on record.")
        return
    print("\n--- All Students ---")
    for name, grades in students.items():
        if grades:
            avg = sum(grades) / len(grades)
            print(f"{name}: {grades}  |  Average: {avg:.2f}")
        else:
            print(f"{name}: No grades yet")


def calculate_average():
    name = input("Enter student name: ").strip()
    if name in students and students[name]:
        avg = sum(students[name]) / len(students[name])
        print(f"Average for {name}: {avg:.2f}")
    elif name in students:
        print(f"{name} has no grades yet.")
    else:
        print("Student not found!")


load_students()

while True:
    menu()
    choice = input("Enter choice: ").strip()

    if choice == "1":
        add_student()
    elif choice == "2":
        add_grade()
    elif choice == "3":
        view_students()
    elif choice == "4":
        calculate_average()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1-5.")
