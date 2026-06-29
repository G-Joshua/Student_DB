from database import Base, engine, SessionLocal
from models import Student
from crud import *

Base.metadata.create_all(bind=engine)

db = SessionLocal()

while True:
    print("\n===== STUDENT MANAGEMENT =====")
    print("1. Create Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Name: ")
        age = int(input("Age: "))
        course = input("Course: ")

        create_student(db, name, age, course)

        print("Student Added Successfully!")

    elif choice == "2":
        students = get_students(db)

        for s in students:
            print(
                f"ID={s.id}, "
                f"Name={s.name}, "
                f"Age={s.age}, "
                f"Course={s.course}"
            )

    elif choice == "3":
        sid = int(input("Student ID: "))
        name = input("New Name: ")
        age = int(input("New Age: "))
        course = input("New Course: ")

        update_student(db, sid, name, age, course)

        print("Student Updated!")

    elif choice == "4":
        sid = int(input("Student ID: "))

        delete_student(db, sid)

        print("Student Deleted!")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid Choice")