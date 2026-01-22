from app.db.database import engine
from app.models.base import Base
from app.services.student_service import (
    add_student,
    get_all_students,
    get_student_by_roll,
    search_students_by_name,
    update_student,
    delete_student,
)



def show_menu():
    Base.metadata.create_all(engine)

    while True:
        print("\n***** STUDENT RECORD MANAGER *****")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter choice (1-6): ").strip()
        

        if choice == "1":
            add_student_menu()
        elif choice == "2":
            view_students_menu()
        elif choice == "3":
            search_student_menu()
        elif choice == "4":
            update_student_menu()
        elif choice == "5":
            delete_student_menu()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. choice must be between 1-6.")

def add_student_menu():
    roll = input("Enter roll number: ").strip()
    if not roll:
        print("Roll can not be empty.")
        return
    if not roll.isdigit():
        print("Roll must be integer")
        return
    
    name = input("Enter name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    
    email = input("Enter email: ").strip()
    if not email:
        print("Email cannot be empty.")
        return
    
    dept = input("Enter department: ").strip()
    if not dept:
        print("Department cannot be empty.")
        return
    
    success = add_student(roll, name, email, dept)
    if success:
        print("Student added successfully.")
    else:
        print("Already exists.")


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

def search_student_menu():
    print("\nSearch Student")
    print("1. Search by Roll Number")
    print("2. Search by Name")

    choice = input("Enter choice (1-2): ").strip()

    if choice == "1":
        roll = input("Enter roll number: ").strip()
        if not roll:
            print("Roll can not be empty.")
            return
        if not roll.isdigit():
            print("Roll must be integer")
            return

        student = get_student_by_roll(roll)
        if student:
            print(f"Roll: {student.roll_number} | Name: {student.name} | Email: {student.email} | Dept: {student.department}")
        else:
            print("Student not found.")

    elif choice == "2":
        name = input("Enter name: ").strip()
        results = search_students_by_name(name)

        if not results:
            print("No students found.")
            return

        for s in results:
            print(f"Roll: {s.roll_number} | Name: {s.name} | Email: {s.email} | Dept: {s.department}")
    else:
        print("Invalid choice.")


def update_student_menu():
    try:
        roll = int(input("Enter roll number to update: ").strip())
    except ValueError:
        print("Invalid roll number.")
        return

    print("Leave field empty to keep current value.")
    new_name = input("New name: ").strip()
    new_email = input("New email: ").strip()
    new_dept = input("New department: ").strip()

    if new_name == "":
        new_name = None

    if new_email == "":
        new_email = None    
    
    if new_dept == "":
        new_dept = None

    updated = update_student(roll, new_name,new_email,new_dept)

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
    
    confirm = input("Are you sure you want to delete? (yes/no): ").strip().lower()

    if confirm != "yes":
        print("Deletion cancelled.")
        return
    deleted = delete_student(roll)

    if deleted:
        print("Student deleted successfully.")
    else:
        print("Student not found.")



