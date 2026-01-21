from app.db.database import engine
from app.models.base import Base
from app.services.student_service import (
    add_student,
    get_all_students,
    update_student,
    delete_student,
)


def show_menu():
    Base.metadata.create_all(engine)

    while True:
        print("\n***** STUDENT RECORD MANAGER *****")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        try:
            choice = input("Enter choice (1-5): ").strip()
        except ValueError:
            print("Invalid input")
            continue

        if choice == "1":
            add_student_menu()
        
        elif choice == "2":
            view_students_menu()

        elif choice == "3":
            update_student_menu()

        elif choice == "4":
            delete_student_menu()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


def add_student_menu():
    try:
        roll = int(input("Enter roll number: ").strip())
    except ValueError:
        print("Roll number must be a number.")
        return

    name = input("Enter name: ").strip()
    email = input("Enter email: ").strip()
    dept = input("Enter department: ").strip()

    if not name or not email:
        print("Name and email cannot be empty.")
        return

    success = add_student(roll, name, email, dept)

    if success:
        print("Student added successfully.")
    else:
        print("Student with this roll number already exists.")


def view_students_menu():
    students = get_all_students()

    if not students:
        print("No students found.")
        return

    print("\n--- STUDENT LIST ---")
    for s in students:
        print(
            f"Roll: {s.roll_number} | "
            f"Name: {s.name} | "
            f"Email: {s.email} | "
            f"Dept: {s.department}"
        )


def update_student_menu():
    try:
        roll = int(input("Enter roll number to update: ").strip())
    except ValueError:
        print("Invalid roll number.")
        return

    print("Leave field empty to keep current value.")
    new_name = input("New name: ").strip()
    new_dept = input("New department: ").strip()

    if new_name == "":
        new_name = None
    if new_dept == "":
        new_dept = None

    updated = update_student(roll, new_dept, new_name)

    if updated:
        print("Student updated successfully.")
    else:
        print("Student not found.")


def delete_student_menu():
    try:
        roll = int(input("Enter roll number to delete: ").strip())
    except ValueError:
        print("Invalid roll number.")
        return

    deleted = delete_student(roll)

    if deleted:
        print("Student deleted successfully.")
    else:
        print("Student not found.")



