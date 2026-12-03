# Student-Marks-Management-System

A simple menu-driven Python program to manage student records and marks. Built as a college project for BCA, KR Mangalam University.

Team Members
#	Name	Roll No.
1	Khushi Dagar	2601060262
2	Nisha	2601060176
3	Shreya Negi	2601060165
4	Soyab Khan	2601060261
About the Project

This program lets a teacher store and manage marks for students in three subjects: Maths, Python and English. It runs in the terminal and uses a simple numbered menu.

Concepts used: List, Dictionary, Functions, Loops, Conditionals, User Input.

Features
Add Student: add a new student with roll number, name and marks (duplicate roll numbers are blocked)
Show All Students: table of every student with percentage and grade
Search Student: view one student's full details by roll number
Update Marks: change marks of a particular subject
Delete Student: remove a student record
Show Topper: find the student with the highest percentage
Exit
How Data Is Stored
A list (students) holds all students.
Each student is a dictionary:
python
{"roll": 1, "name": "Aarav", "marks": {"Maths": 85, "Python": 90, "English": 75}}
Grading Scale
Percentage	Grade
90 and above	A+
75 to 89	A
60 to 74	B
40 to 59	C
Below 40	Fail
How to Run
Install Python 3.
Save the code as test.py.
Run in terminal:
bash
python test.py
Work Division
Member	Roll No.	Responsibility
Khushi Dagar	2601060262	Data setup (students list, subjects), find_student(), add_student()
Nisha	2601060176	calculate_percentage(), get_grade(), show_all()
Shreya Negi	2601060165	search_student(), update_marks()
Soyab Khan	2601060261	delete_student(), show_topper(), main() menu
Sample Menu
===== STUDENT MARKS MANAGEMENT SYSTEM =====
1. Add Student
2. Show All Students
3. Search Student
4. Update Marks
5. Delete Student
6. Show Topper
7. Exit
Enter choice:
Possible Future Improvements
Save data to a file so records are not lost on exit
Validate marks (0 to 100) and handle non-numeric input
Add more subjects
Sort students by rank
