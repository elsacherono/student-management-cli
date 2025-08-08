# cli.py

from student import Student
import storage

def print_menu():
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Edit Student")
    print("5. Delete Student")
    print("6. Calculate Average Grade")
    print("7. Save & Exit")

def add_student(students):
    name = input("Name: ")
    age = int(input("Age: "))
    class_level = input("Class Level: ")
    subjects = input("Subjects (comma separated): ").split(",")
    grades = list(map(int, input("Grades (comma separated): ").split(",")))
    student = Student(name, age, class_level, subjects, grades)
    students.append(student)
    print(f"✅ Added {name}.")

def view_students(students):
    if not students:
        print("No students found.")
        return
    for i, s in enumerate(students):
        print(f"{i+1}. {s}")

def search_student(students):
    keyword = input("Enter name or ID to search: ").lower()
    found = False
    for i, s in enumerate(students):
        if keyword in s.name.lower() or keyword == str(i+1):
            print(f"Found: {s}")
            found = True
    if not found:
        print("❌ Student not found.")

def edit_student(students):
    view_students(students)
    index = int(input("Enter student number to edit: ")) - 1
    if 0 <= index < len(students):
        s = students[index]
        print("Leave blank to keep current value.")
        name = input(f"Name [{s.name}]: ") or s.name
        age = input(f"Age [{s.age}]: ")
        class_level = input(f"Class Level [{s.class_level}]: ") or s.class_level
        subjects = input("Subjects (comma separated): ")
        grades = input("Grades (comma separated): ")

        s.name = name
        s.age = int(age) if age else s.age
        s.class_level = class_level
        if subjects:
            s.subjects = subjects.split(",")
        if grades:
            s.grades = list(map(int, grades.split(",")))
        print("✅ Student updated.")
    else:
        print("❌ Invalid student number.")

def delete_student(students):
    view_students(students)
    index = int(input("Enter student number to delete: ")) - 1
    if 0 <= index < len(students):
        name = students[index].name
        students.pop(index)
        print(f"✅ Deleted {name}.")
    else:
        print("❌ Invalid student number.")

def calculate_average(students):
    for s in students:
        print(f"{s.name} - Average Grade: {s.calculate_average():.2f}")
