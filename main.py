# main.py

import cli
import storage

def main():
    students = storage.load_students()
    
    while True:
        cli.print_menu()
        choice = input("Enter choice (1-7): ")

        if choice == "1":
            cli.add_student(students)
        elif choice == "2":
            cli.view_students(students)
        elif choice == "3":
            cli.search_student(students)
        elif choice == "4":
            cli.edit_student(students)
        elif choice == "5":
            cli.delete_student(students)
        elif choice == "6":
            cli.calculate_average(students)
        elif choice == "7":
            storage.save_students(students)
            print("📁 Data saved. Exiting.")
            break
        else:
            print("❌ Invalid choice. Try again.")

if __name__ == "__main__":
    main()
