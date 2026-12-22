import json
from pathlib import Path
from models.students import Student

DATA_FILE = Path(__file__).parent.parent / "data" / "students.json"


def save_students(students):
    data = []

    for student in students:
        student_data = {
            "student_id": student.student_id,
            "name": student.name,
            "age": student.age,
            "group": student.group,
            "grades": student.grades,
        }
        data.append(student_data)

    with open(DATA_FILE,"w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)



def load_students():
    if not DATA_FILE.exists():
        return []

    try:
      with open(DATA_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)
    except json.JSONDecodeError:
        print("Error: Json file is corrupted!")
        return []

    students = []

    for item in data:
        student = Student(
            item["student_id"],
            item["name"],
            item["age"],
            item["group"]
        )

        student.grades = item["grades"]

        students.append(student)

    return students