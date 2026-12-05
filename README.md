# 🎓 Student Marks Management System

A menu-driven Python program that lets a teacher add, view, search, update and delete student records, and automatically calculates percentages, grades and the class topper.

> Built as a BCA (AI & DS) project at **K.R. Mangalam University**.

---

## 📑 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Tech and Concepts Used](#-tech-and-concepts-used)
- [How It Works](#how-it-works)
- [Getting Started](#-getting-started)
- [Sample Output](#-sample-output)
- [Grading Scale](#-grading-scale)
- [Team and Work Division](#-team-and-work-division)
- [Future Improvements](#-future-improvements)

---

## 📌 Overview

This program stores and manages marks for students in three subjects: **Maths, Python and English**. It runs entirely in the terminal and is controlled through a simple numbered menu, so no setup beyond Python is needed.

## ✨ Features

| # | Feature | Description |
|---|---------|-------------|
| 1 | **Add Student** | Add a student with roll number, name and marks. Duplicate roll numbers are blocked. |
| 2 | **Show All Students** | Display every student in a table with percentage and grade. |
| 3 | **Search Student** | View one student's full details using their roll number. |
| 4 | **Update Marks** | Change the marks of a particular subject for a student. |
| 5 | **Delete Student** | Remove a student record. |
| 6 | **Show Topper** | Find the student with the highest percentage. |
| 7 | **Exit** | Close the program. |

## 🛠 Tech and Concepts Used

- **Language:** Python 3
- **Concepts:** Lists, Dictionaries, Functions, Loops, Conditionals, User Input

<a name="how-it-works"></a>
## ⚙️ How It Works

- All students are kept in a **list** called `students`. Each student is a **dictionary**: 

```python
{"roll": 1, "name": "Aarav", "marks": {"Maths": 85, "Python": 90, "English": 75}}
```

Percentage is calculated from the three subject marks, and the grade is assigned from the percentage using the scale below.

## 🚀 Getting Started

**Prerequisite:** [Python 3](https://python.org) installed on your system.

1. Download or clone this repository.
2. Save the code as `test.py` (or use the provided file).
3. Open a terminal in the project folder and run:

```bash
python test.py
```

## 🖥 Sample Output

**Main menu**

```
===== STUDENT MARKS MANAGEMENT SYSTEM =====
1. Add Student
2. Show All Students
3. Search Student
4. Update Marks
5. Delete Student
6. Show Topper
7. Exit
Enter choice:
```

**Example student record** (Maths 85, Python 90, English 75)

| Roll | Name | Percentage | Grade |
|------|------|------------|-------|
| 1 | Aarav | 83.33% | A |

## 🏆 Grading Scale

Boundaries include the lower value (for example, exactly 75% is grade A).

| Percentage | Grade |
|------------|-------|
| 90 and above | A+ |
| 75 to 89 | A |
| 60 to 74 | B |
| 40 to 59 | C |
| Below 40 | Fail |

## 👥 Team and Work Division

| Member | Roll No. | Responsibility |
|--------|----------|----------------|
| Khushi Dagar | 2601060262 | Data setup (`students` list, `subjects`), `find_student()`, `add_student()` |
| Nisha | 2601060176 | `calculate_percentage()`, `get_grade()`, `show_all()` |
| Shreya Negi | 2601060165 | `search_student()`, `update_marks()` |

## 🔮 Future Improvements

- [ ] Save data to a file so records are not lost on exit
- [ ] Validate marks (0 to 100) and handle non-numeric input
- [ ] Add more subjects
- [ ] Sort students by rank

---

<p align="center">Made with ❤️ by the team at K.R. Mangalam University</p>
