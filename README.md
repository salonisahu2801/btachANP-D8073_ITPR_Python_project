# Student Performance Record System

**GitHub repository name:** `btachANP-D8073_ITPR_Python_project`

A beginner-friendly Python project that stores student marks and calculates total, average, percentage, result, and grade. Student records are saved in a JSON file, so they remain available after the program closes.

## Features

- Add a student with roll number, name, branch, and marks.
- View all student records.
- Search by roll number.
- Update marks.
- Delete a student.
- Find the class topper.
- Sort students by percentage (highest first).
- Validate marks from 0 to 100.
- Automatically calculate total, average, percentage, pass/fail, and grade.

## Requirements

- Python 3.9 or later
- No external Python packages required

## Run the project

1. Download or clone this repository.
2. Open the project folder in VS Code.
3. Open the terminal in VS Code.
4. Run:

   ```bash
   python main.py
   ```

5. Choose an option from the menu.

## Subjects and grading

The four subjects are Python, SQL, Excel, and PowerBI. Each subject is out of 100.

A student passes only if they score at least 40 in **every** subject.

| Average marks | Grade |
|---|---|
| 90–100 | A+ |
| 80–89.99 | A |
| 70–79.99 | B+ |
| 60–69.99 | B |
| 50–59.99 | C |
| 40–49.99 | D |
| Any subject below 40 | F (Fail) |

## Project structure

```text
Student_Performance_Record/
├── main.py
├── student_manager.py
├── README.md
├── .gitignore
└── data/
    └── students.json
```

## GitHub upload

Create a **public** repository with this exact name:

`btachANP-D8073_ITPR_Python_project`

Then, from the project folder, run:

```bash
git init
git add .
git commit -m "Add Student Performance Record project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/btachANP-D8073_ITPR_Python_project.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. If the repository already exists and has a remote configured, do not run `git remote add origin` again; use `git remote -v` to check it.

## Sample student details

You can enter sample records such as:

- 1101, Rohit, Data Science — Python 89, SQL 85, Excel 98, PowerBI 99
- 1102, Mohit, Data Science — Python 81, SQL 89, Excel 94, PowerBI 96
