# Student Management System

A beginner-friendly **B.Tech CSE project** built with Python, Tkinter and SQLite. It provides a graphical interface to manage student records.

## Features
- Add student records
- View all saved students in a table
- Search by student name or roll number
- Update selected student details
- Delete student records with confirmation
- Prevent duplicate roll numbers
- Store data locally in an SQLite database

## Technologies
- **Python 3** — application logic
- **Tkinter** — graphical user interface (GUI)
- **SQLite** — database (included with Python)

## Requirements
- Python 3.9 or newer
- Tkinter (usually included with standard Python installations)

No third-party Python packages are required.

## How to run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python main.py
   ```

   On some systems, use `python3 main.py`.

4. The application window will open. Add a student using the form.

The `students.db` database file is created automatically in the project folder the first time the application runs.

## Project structure

```text
student-management-system/
├── main.py
├── README.md
└── .gitignore
```

## Database fields

| Field | Description |
|---|---|
| Roll Number | Unique student identifier |
| Student Name | Student's full name |
| Department | Course or department |
| Semester | Current semester |
| Email | Optional email address |

## Learning outcomes
This project demonstrates Python functions, classes, event handling, GUI design, SQL queries, database connectivity and CRUD operations (Create, Read, Update and Delete).

## Future improvements
- Attendance management
- Marks and grade calculation
- Export student records to CSV
- Login system for administrators

## Author
Add your name here.
