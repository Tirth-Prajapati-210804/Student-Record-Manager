from app.db.database import SessionLocal
from app.models.student import Student


def add_student(roll_number, name, email, department):
    session = SessionLocal()

    existing = session.query(Student).filter(Student.roll_number == roll_number).first()

    if existing:
        session.close()
        return False

    student = Student(
        roll_number=roll_number, name=name, email=email, department=department
    )

    try:
        session.add(student)
        session.commit()
    except Exception as e:
        session.rollback()
        print("Error:", e)
    session.close()
    return True


def get_all_students():
    session = SessionLocal()
    students = session.query(Student).all()
    session.close()
    return students


def get_student_by_roll(roll_number):
    session = SessionLocal()
    student = session.query(Student).filter(Student.roll_number == roll_number).first()
    session.close()
    return student


def get_student_count():
    session = SessionLocal()
    count = session.query(Student).count()
    session.close()
    return count


def search_students_by_name(name):
    session = SessionLocal()
    students = session.query(Student).filter(Student.name == name).all()
    session.close()
    return students


def update_student(roll_number, new_department=None, new_name=None):
    session = SessionLocal()
    student = session.query(Student).filter(Student.roll_number == roll_number).first()

    if not student:
        session.close()
        return False

    if new_name:
        student.name = new_name

    if new_department:
        student.department = new_department

    session.commit()
    session.close()
    return True


def delete_student(roll_number):
    session = SessionLocal()
    student = session.query(Student).filter(Student.roll_number == roll_number).first()

    if not student:
        session.close()
        return False

    session.delete(student)
    session.commit()
    session.close()
    return True
