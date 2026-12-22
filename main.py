from models.students import Student
from models.student_manager import StudentManager
from utils.validators import (validate_age, validate_grade, validate_name)
from utils.input_helpers import get_valid_input
from services.storage import save_students, load_students
from services.database import create_tables

create_tables()

print("Database initialized successfully!")

manager = StudentManager()
manager.students = load_students()


def add_student(manager):
    print("\n--- Add New Student ---")

    student_id = input("Enter student ID: ")
    name = input("Enter student name: ")

    if not validate_name(name):
        print("Invalid name!")
        return

    age = get_valid_input(
        "Enter student age: ",
        validate_age,
        "Age must be greater than zero!"
    )

    grade = get_valid_input(
        "Enter student grade: ",
        validate_grade,
        "Grade must be between 1 and 5!"
    )

    group = input("Enter student group: ")

    student = Student(student_id, name, age, group)
    student.add_grade(grade)

    manager.add_student(student)
    save_students(manager.students)


def display_students(manager):
    print("\n--- All Students ---")
    manager.display_all_students()


def find_student(manager):
    print("\n -------Find Student-----")

    student_id = input("Enter student id")
    student = manager.find_student_by_id(student_id)

    if student:
        student.display_info()
    else:
        print("Student not found")


def remove_student(manager):
    print("\n-------Remove Student-----")

    student_id = input("Enter student ID ").strip()

    if not student_id:
        print("Error: Student id cannot be empty")
        return

    manager.remove_student(student_id)
    save_students(manager.students)


def edit_student(manager):
    print("\n----Edit student-----")

    student_id = input("Enter student id")
    student = manager.find_student_by_id(student_id)

    if not student:
        print("Student not found")
        return

    print("\n Update Name")
    print("Update Age")
    print("Update Group")

    choise = input("Choes an option:")

    if choise == "1":
        value = input("Enter new name")
        if not validate_name(value):
            print("Invalid Name")
            return
        manager.update_student(student_id,"name", value)
        save_students(manager.students)


    elif choise == "2":
        value = get_valid_input(
            "Enter new age: ",
            validate_age,
            "Invalid age!"
        )

        manager.update_student(student_id, "age", value)
        save_students(manager.students)

    elif choise == "3":
        value = input("Enter new group: ")

        if not value.strip():
            print("Group cannot be empty!")
            return

        manager.update_student(student_id, "group", value)
        save_students(manager.students)

    else:
        print("Invalid option")


actions = {
    "1": lambda: add_student(manager),
    "2": lambda: display_students(manager),
    "3": lambda: find_student(manager),
    "4": lambda: remove_student(manager),
    "5": lambda: edit_student(manager),
}

while True:
    print("======================================")
    print("     STUDENT MANAGEMENT SYSTEM")
    print("======================================")

    print("1. Add Student")
    print("2. Display All Students")
    print("3. Find Student")
    print("4. Remove Student")
    print("5. Edit Student")
    print("6. Exit")

    choise = input("Choose an option:")
    if choise == "6":
        print("Goodbye!")
        break

    action = actions.get(choise)
    if action:
        action()
    else:
        print("Invalid option! Try again.")

#
# student1 = Student(1, "Ivan", 11, "A2")
# student2 = Student(2, "John", 31, "A2")
# student3 = Student(3, "John", 31, "A2")
#
# student2.age = 14
#
# manager.add_student(student1)
# manager.add_student(student2)
# manager.add_student(student3)
# manager.display_all_students()
# # manager.remove_student(1)
#
# # result = manager.find_student_by_id(1)
# result2 = manager.find_student_by_name("Ь")
#
# if result2:
#   print(result2.display_info())
# else:
#     print("Student not found")

# if result:
#   print(result.display_info())
# else:
#     print("Student not found")

# students = [student1, student2]
#
# student1.add_grade(3)
# student1.add_grade(4)
# student1.add_grade(5)
#
# student2.add_grade(5)
# student2.add_grade(4)
# student2.add_grade(5)
#
# for student in students:
#     print(f"Name: {student.name}")
#     print(f"Name: {student.grades}")
#     print(f"Average: {round(student.calculate_average(), 2)}")

# print("Application started successfully!")
# print("Version: 1.0")
# print("Developed with Python")
