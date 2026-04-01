# Student Grade Manager

A simple command-line application to manage students and their grades, written in Python.

## Features

- Add students by name
- Add grades (0–100) for any student
- View all students and their grades with averages
- Calculate the average grade for a specific student
- Data is automatically saved to `students.json` and loaded on startup

## Requirements

- Python 3.6 or higher
- No external dependencies

## Usage

Run the program from the terminal:

```bash
python main.py
```

You will see a menu with the following options:

```
--- Student Grade Manager ---
1. Add Student
2. Add Grade
3. View Students
4. Calculate Average
5. Exit
```

### Menu Options

| Option | Description |
|--------|-------------|
| 1 | Add a new student by name |
| 2 | Add a grade (0–100) to an existing student |
| 3 | View all students, their grades, and averages |
| 4 | Calculate and display the average for a specific student |
| 5 | Exit the program |

## Data Storage

All student data is automatically saved to `students.json` in the same directory as `main.py`. The file is updated every time a student or grade is added, so your data is preserved between sessions.

### Example `students.json`

```json
{
  "Alice": [85, 92, 78],
  "Bob": [70, 65, 88]
}
```

## Example Session

```
--- Student Grade Manager ---
1. Add Student
...
Enter choice: 1
Enter student name: Alice
Student added!

Enter choice: 2
Enter student name: Alice
Enter grade: 90
Grade added!

Enter choice: 3
--- All Students ---
Alice: [90.0]  |  Average: 90.00
```
