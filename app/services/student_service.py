from app.db.database import SessionLocal
from app.models.student import Student


def add_student(roll_number, name, email, department):
    session = SessionLocal()
    try:
        existing = session.query(Student).filter(Student.roll_number == roll_number).first()

        if existing:
            return False

        student = Student(
            roll_number=roll_number,
            name=name,
            email=email,
            department=department
        )

        session.add(student)
        session.commit()
        return True
    
    except Exception as e:
        session.rollback()
        print("An unexpected error occurred. Please try again.")
        return False
    
    finally:
        session.close()


def get_all_students():
    session = SessionLocal()
    try:
        students = session.query(Student).order_by(Student.roll_number).all()
        return students
    
    except Exception as e:
        print("An unexpected error occurred. Please try again.")
        return []
    
    finally:
        session.close()


def get_student_by_roll(roll_number):
    session = SessionLocal()
    try:
        student = session.query(Student).filter(Student.roll_number == roll_number).first()
        return student

    except Exception as e:
        print("An unexpected error occurred. Please try again.")
        return None
    
    finally:
        session.close()


def search_students_by_name(name):
    session = SessionLocal()
    try:
        students = session.query(Student).filter(Student.name == name).all()
        return students
    
    except Exception as e:
        print("An unexpected error occurred. Please try again.")
        return []
    
    finally:
        session.close()

def update_student(roll_number, new_name=None, new_email=None, new_department=None):
    session = SessionLocal()
    try:
        student = session.query(Student).filter(Student.roll_number == roll_number).first()

        if not student:
            return False

        if new_name:
            student.name = new_name

        if new_email:
            student.email = new_email

        if new_department:
            student.department = new_department

        session.commit()
        return True
    
    except Exception as e:
        session.rollback()
        print("An unexpected error occurred. Please try again.")
        return False
    
    finally:
        session.close()


def delete_student(roll_number):
    session = SessionLocal()
    try:
        student = session.query(Student).filter(Student.roll_number == roll_number).first()

        if not student:
            return False

        session.delete(student)
        session.commit()
        return True
    
    except Exception as e:
        session.rollback()
        print("An unexpected error occurred. Please try again.")
        return False
    
    finally:
        session.close()
