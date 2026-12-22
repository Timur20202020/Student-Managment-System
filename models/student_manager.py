from models.students import Student


class StudentManager:

    def __init__(self):
        self.students = []

    def add_student(self, student):

        existing_student = self.find_student_by_id(
            student.student_id
        )

        if existing_student:
            print("Error: Student ID already exists!")
            return

        self.students.append(student)
        print(f"Student {student.name} added succesfully!")

    def display_all_students(self):
        if not self.students:
            print("Students not found")
            return
        for student in self.students:
            student.display_info()
            print("-----------")

    def find_student_by_id(self, student_id: str) -> Student | None:
        for student in self.students:
            if student.student_id == student_id:
                return student

        return None

    def find_student_by_name(self, name):
        for student in self.students:
            if student.name == name:
                return student
        return None

    def remove_student(self, student_id: str) -> None:

        student = self.find_student_by_id(student_id)

        if student:
            self.students.remove(student)
            print(f"Student {student.name} removed succesfully")
        else:
            print("Student not found")

    def update_student(self, student_id, field, value):

        student = self.find_student_by_id(student_id)

        if not student:
            print("Student not found")
            return

        if field == "name":
            student.name = value

        if field == "age":
            student.age = value

        if field == "group":
            student.group = value

        else:
            print("Invalid field")
            return

        print("Student information updated successfully!")
