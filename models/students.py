class Student:
    def __init__(self, student_id, name, age, group):
        self.student_id: str = student_id
        self.name: str = name
        self.age: int = age
        self.group: str = group
        self.grades = []

    def display_info(self):
        print(f"Student_id: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Group: {self.group}")
        print(f"Grades: {self.grades}")

    def add_grade(self, grade):
        self.grades.append(grade)

    def calculate_average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)
