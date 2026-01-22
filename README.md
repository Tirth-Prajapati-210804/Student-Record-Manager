# Student Record Manager

## About the Project

Student Record Manager is a command-line application built to manage student records using a clean, layered architecture.The project started as a simple file-based system and was later refactored into a database-driven application using SQLAlchemy ORM.The project focuses on implementing real-world CRUD operations with clean architecture and safe data handling.

## Features

**Add Students** - With validation for roll numbers and emails
**View All Students** - Clean table format, sorted by roll number
**Search Students** - Find by roll number or search by name
**Update Records** - Modify student details selectively
**Delete Students** - With confirmation to prevent accidents
**Duplicate Prevention** - Roll numbers and emails must be unique
**Input Validation** - For safe user interaction
**Error Handling** - For handling runtime errors and avoid crashing

## Technologies Used

- Python
- SQLAlchemy (ORM)
- SQLite Database

## Project Structure

```
StudentRecordManager/
│
├── app/
│   ├── db/
│   │   ├── __init__.py
│   │   └── database.py          # SQLAlchemy setup
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── base.py              # Base class for models
│   │   └── student.py           # Student model with timestamps
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   └── student_service.py   # All CRUD operations
│   │
│   └── ui/
│       ├── __init__.py
│       └── menu.py              # Command-line interface
│
├── Legacy_v1(old)/
│   ├── student_manager.py       # Original version (if exists)
│   └── students.txt
│
├── .gitignore
├── main.py                      # Entry point
├── README.md
└── requirements.txt
```

## How to Run the Project

- Make sure Python is installed

```bash
# Clone or download this project
cd StudentRecordManager

# Install dependencies (just SQLAlchemy)
pip install -r requirements.txt

# Run the application
python main.py
```

The database (`students.db`) will be created automatically on first run.

## Learning Outcome

- Designing modular Python applications
- Using SQLAlchemy ORM for database operations
- Implementing safe CRUD workflows with validation
- Migrating from file-based storage to a relational database
- Writing maintainable and readable command-line applications

## Future Enhancements

1. **Enhanced Features**
   - Import students from CSV
   - Export data to Excel
   - Attendance tracking
   - Grade management
2. **Web Version**
   - Flask/FastAPI REST API
   - React frontend
   - User authentication
   - Role-based access control

### Legacy Version

The `legacy_v1` folder contains the original file-based implementation of the project.
It is kept intentionally to demonstrate the evolution of the codebase before migrating
to a database-backed architecture.

## Author

Tirth Prajapati
