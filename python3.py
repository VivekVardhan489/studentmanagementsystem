import json
import os

# -------------------------------
# Student Class
# -------------------------------
class Student:
    def __init__(self, roll_no, name, age, marks):
        self.roll_no = roll_no
        self.name = name
        self.age = age
        self.marks = marks

    def to_dict(self):
        """Convert student object to dictionary for JSON storage."""
        return {
            "roll_no": self.roll_no,
            "name": self.name,
            "age": self.age,
            "marks": self.marks
        }

# -------------------------------
# File Handling Functions
# -------------------------------
DATA_FILE = "students.json"

def load_students():
    """Load students from JSON file."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, IOError):
        return []

def save_students(students):
    """Save students list to JSON file."""
    try:
        with open(DATA_FILE, "w") as file:
            json.dump(students, file, indent=4)
    except IOError:
        print("Error: Could not save data.")

# -------------------------------
# Core Functions
# -------------------------------
def add_student():
    """Add a new student."""
    try:
        roll_no = int(input("Enter Roll Number: "))
        name = input("Enter Name: ").strip()
        age = int(input("Enter Age: "))
        marks = float(input("Enter Marks: "))

        if age <= 0 or marks < 0 or marks > 100:
            print("Invalid age or marks. Please try again.")
            return

        students = load_students()

        # Check for duplicate roll number
        if any(s["roll_no"] == roll_no for s in students):
            print("Error: Roll number already exists.")
            return

        new_student = Student(roll_no, name, age, marks)
        students.append(new_student.to_dict())
        save_students(students)
        print("Student added successfully!")

    except ValueError:
        print("Invalid input. Please enter correct data types.")

def view_students():
    """View all students."""
    students = load_students()
    if not students:
        print("No students found.")
        return

    print("\n--- Student List ---")
    for s in students:
        print(f"Roll No: {s['roll_no']}, Name: {s['name']}, Age: {s['age']}, Marks: {s['marks']}")
    print("--------------------\n")

def search_student():
    """Search student by roll number."""
    try:
        roll_no = int(input("Enter Roll Number to search: "))
        students = load_students()
        found = next((s for s in students if s["roll_no"] == roll_no), None)
        if found:
            print(f"Found: Roll No: {found['roll_no']}, Name: {found['name']}, Age: {found['age']}, Marks: {found['marks']}")
        else:
            print("Student not found.")
    except ValueError:
        print("Invalid roll number.")

def delete_student():
    """Delete student by roll number."""
    try:
        roll_no = int(input("Enter Roll Number to delete: "))
        students = load_students()
        new_students = [s for s in students if s["roll_no"] != roll_no]
        if len(new_students) == len(students):
            print("Student not found.")
        else:
            save_students(new_students)
            print("Student deleted successfully.")
    except ValueError:
        print("Invalid roll number.")

# -------------------------------
# Menu System
# -------------------------------
def menu():
    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

# -------------------------------
# Main Entry Point
# -------------------------------
if __name__ == "__main__":
    menu()
