from models import Student


def create_student(db, name, age, course):
    student = Student(
        name=name,
        age=age,
        course=course
    )

    db.add(student)
    db.commit()
    db.refresh(student)

    return student


def get_students(db):
    return db.query(Student).all()


def update_student(db, student_id, name, age, course):
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if student:
        student.name = name
        student.age = age
        student.course = course

        db.commit()

    return student


def delete_student(db, student_id):
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if student:
        db.delete(student)
        db.commit()

    return student