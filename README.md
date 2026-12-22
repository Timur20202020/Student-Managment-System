# Student Management System

A console-based Student Management System built with Python.

This project is designed to practice Python fundamentals, object-oriented programming, data validation, and database management.

## Features

- Add new students
- Display all students
- Search students by ID
- Search students by name
- Update student information
- Remove students
- Validate user input
- Manage student grades
- Calculate average grades
- Store student data
- SQLite database integration

## Technologies

- Python 3
- Object-Oriented Programming (OOP)
- SQLite
- JSON (initial storage implementation)
- Exception Handling
- pathlib

## Project Structure

```text
student_management_system/
│
├── models/
│   ├── student.py
│   └── student_manager.py
│
├── services/
│   ├── database.py
│   └── storage.py
│
├── utils/
│   ├── validators.py
│   └── input_helpers.py
│
├── data/
│   └── students.db
│   └── students.json
│
├── tests/
│
├── main.py
├── README.md
└── .gitignore
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Timur20202020/Student-Managment-System
```

2. Open the project directory:

```bash
cd student_management_system
```

3. Run the application:

```bash
python main.py
```

## Project Status

Currently under development.

SQLite integration is in progress.

## Learning Goals

This project is being developed to improve practical Python programming skills and understand how to build structured applications.

## Author

Python Developer in Progress
