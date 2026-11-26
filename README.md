# Student Management System

A console-based Student Management System built with Python using Object-Oriented Programming (OOP) principles. The project demonstrates clean code organization, separation of responsibilities, data persistence using JSON, and practical software design patterns.

The goal of this project is to practice building a maintainable Python application by applying real-world programming concepts such as classes, encapsulation, validation, service layers, and repository patterns.

---

## Features

### Student Management

- Add new students
- View all students
- Search students
- Update student information
- Delete students
- Validate student input data
- Prevent duplicate student IDs

### Data Persistence

- Store student records in JSON format
- Load student data when the application starts
- Save changes automatically after modifications

### Validation

The project includes validation for:

- Student ID
- Name
- Age
- Gender
- Email
- Phone number
- Admission date

Invalid input is rejected before creating or updating student objects.

---

# Project Architecture

The application follows a layered architecture:

```
Student Management System

│
├── main.py
│       Application entry point
│       Handles user interaction and menus
│
├── models/
│       Data models
│
│       └── student.py
│              Student entity
│
├── services/
│       Business logic layer
│
│       └── student_service.py
│              Student operations
│
├── repositories/
│       Data access layer
│
│       └── student_repository.py
│              JSON file operations
│
├── validators/
│       Input validation
│
│       └── student_validator.py
│
├── utils/
│       Helper functions
│
└── data/
        students.json
        Application data storage
```

---

# Design Concepts Used

## Object-Oriented Programming

The project demonstrates:

- Classes and objects
- Encapsulation
- Private attributes
- Properties (`@property`)
- Instance methods
- Class methods
- Static methods
- Type hints

---

## Separation of Responsibilities

Each layer has a specific responsibility.

### Model

Responsible for:

- Representing student data
- Maintaining object consistency
- Data conversion (`to_dict()` / `from_dict()`)

Example:

```
Student Object
        |
        |
        ↓
Dictionary
```

---

### Service Layer

Responsible for:

- Business rules
- Student operations
- Duplicate checking
- Coordinating repository operations

Example:

```
StudentService
        |
        |
        ↓
StudentRepository
```

---

### Repository Layer

Responsible for:

- Reading JSON data
- Writing JSON data
- Converting stored data into objects

Example:

```
students.json
       |
       |
       ↓
Student Objects
```

---

# Requirements

- Python 3.10+
- No external libraries required

---

# How to Run

Clone the repository:

```bash
git clone <repository-url>
```

Navigate to the project directory:

```bash
cd Student-Management-System-OOP
```

Run the application:

```bash
python main.py
```

---

# Example Workflow

```
1. Add Student

Enter Student ID:
101

Enter Name:
Ali Ahmed

Enter Age:
20

Student added successfully
```

The data is saved automatically:

```
data/students.json
```

---

# Future Improvements

Planned enhancements:

## Additional Modules

- Teacher Management
- Course Management
- Enrollment Management
- Attendance Management
- Marks Management

## Database Integration

Replace JSON storage with:

- SQLite
- PostgreSQL

using the same repository pattern.

## Backend API

Convert the application into a web application using:

- FastAPI
- SQLAlchemy
- PostgreSQL

## Testing

Add:

- Unit tests
- Integration tests
- Automated validation tests

---

# Learning Objectives

This project was created to practice:

- Python OOP design
- Clean architecture
- Software design principles
- Exception handling
- Data persistence
- Maintainable application structure

---

## Author

Ismail

Python Backend Engineer | Data Engineer
