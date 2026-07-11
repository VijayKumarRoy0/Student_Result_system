import numpy as np
from student import students, subjects


def result_analysis():

    if len(students) == 0:
        print("\n❌ No Student Records Found.")
        return

    # ===============================
    # Create Marks Matrix
    # ===============================
    marks_matrix = np.array([student.marks for student in students])

    total_students = len(students)

    # ===============================
    # Overall Statistics
    # ===============================
    overall_average = np.mean(marks_matrix)
    overall_highest = np.max(marks_matrix)
    overall_lowest = np.min(marks_matrix)

    # ===============================
    # Student Totals
    # ===============================
    student_totals = np.sum(marks_matrix, axis=1)

    topper_index = np.argmax(student_totals)
    topper = students[topper_index]

    # ===============================
    # Pass / Fail
    # ===============================
    pass_count = np.count_nonzero(np.all(marks_matrix >= 40, axis=1))
    fail_count = total_students - pass_count

    # ===============================
    # Subject Analysis
    # ===============================
    subject_average = np.mean(marks_matrix, axis=0)
    subject_highest = np.max(marks_matrix, axis=0)
    subject_lowest = np.min(marks_matrix, axis=0)

    print("\n" + "=" * 70)
    print("             RESULT ANALYSIS")
    print("=" * 70)

    print(f"Total Students : {total_students}")
    print(f"Overall Average: {overall_average:.2f}")
    print(f"Highest Marks  : {overall_highest}")
    print(f"Lowest Marks   : {overall_lowest}")

    print("\nTopper")
    print("-" * 40)
    print(f"Roll No : {topper.roll}")
    print(f"Name    : {topper.name}")
    print(f"Total   : {student_totals[topper_index]}")

    print("\nPass Students :", pass_count)
    print("Fail Students :", fail_count)

    print("\n" + "=" * 70)
    print("          SUBJECT WISE ANALYSIS")
    print("=" * 70)

    for i in range(len(subjects)):

        print(f"\nSubject : {subjects[i]}")
        print(f"Average : {subject_average[i]:.2f}")
        print(f"Highest : {subject_highest[i]}")
        print(f"Lowest  : {subject_lowest[i]}")

    print("=" * 70)

    # ==========================================================
# CLASS TOPPER
# ==========================================================

def class_topper():

    if len(students) == 0:
        print("\n❌ No Student Records Found.")
        return

    marks_matrix = np.array([student.marks for student in students])

    student_totals = np.sum(marks_matrix, axis=1)

    topper_index = np.argmax(student_totals)

    topper = students[topper_index]

    print("\n" + "=" * 70)
    print("                  🏆 CLASS TOPPER")
    print("=" * 70)

    print(f"Roll Number : {topper.roll}")
    print(f"Name        : {topper.name}")

    print("\nMarks")

    for subject, mark in zip(subjects, topper.marks):
        print(f"{subject:<12}: {mark}")

    print("-" * 40)

    print(f"Total       : {topper.total()}")
    print(f"Average     : {topper.average():.2f}")
    print(f"Percentage  : {topper.percentage():.2f}%")
    print(f"Grade       : {topper.grade()}")
    print(f"Status      : {topper.status()}")

    print("=" * 70)

    # ==========================================================
# TOP 3 STUDENTS
# ==========================================================

def top_3_students():

    if len(students) == 0:
        print("\n❌ No Student Records Found.")
        return

    if len(students) < 3:
        print("\n❌ At least 3 students are required.")
        return

    # Marks Matrix
    marks_matrix = np.array([student.marks for student in students])

    # Total Marks
    student_totals = np.sum(marks_matrix, axis=1)

    # Descending Order
    top_indexes = np.argsort(student_totals)[::-1]

    print("\n" + "=" * 70)
    print("                 🏆 TOP 3 STUDENTS")
    print("=" * 70)

    medals = ["🥇", "🥈", "🥉"]

    for i in range(3):

        student = students[top_indexes[i]]

        print(f"\n{medals[i]} Rank {i+1}")
        print("-" * 40)
        print(f"Roll Number : {student.roll}")
        print(f"Name        : {student.name}")
        print(f"Total       : {student.total()}")
        print(f"Percentage  : {student.percentage():.2f}%")
        print(f"Grade       : {student.grade()}")

    print("=" * 70)


    # ==========================================================
# GRADE REPORT
# ==========================================================

def grade_report():

    if len(students) == 0:
        print("\n❌ No Student Records Found.")
        return

    grades = []

    for student in students:
        grades.append(student.grade())

    grade_count = {}

    for grade in grades:

        if grade in grade_count:
            grade_count[grade] += 1
        else:
            grade_count[grade] = 1

    print("\n" + "=" * 60)
    print("               GRADE REPORT")
    print("=" * 60)

    order = ["A+", "A", "B", "C", "D", "F"]

    for grade in order:

        count = grade_count.get(grade, 0)

        print(f"{grade:<3} : {count} Student(s)")

    print("=" * 60)

    # ==========================================================
# EXPORT REPORT
# ==========================================================

import csv

def export_report():

    if len(students) == 0:
        print("\n❌ No Student Records Found.")
        return

    with open("student_report.csv", "w", newline="") as file:

        writer = csv.writer(file)

        header = [
            "Roll Number",
            "Name",
            *subjects,
            "Total",
            "Average",
            "Percentage",
            "Grade",
            "Status"
        ]

        writer.writerow(header)

        for student in students:

            row = [
                student.roll,
                student.name,
                *student.marks.tolist(),
                student.total(),
                f"{student.average():.2f}",
                f"{student.percentage():.2f}",
                student.grade(),
                student.status()
            ]

            writer.writerow(row)

    print("\n✅ Report Exported Successfully.")
    print("📄 File Name : student_report.csv")

    # ==========================================================
# DASHBOARD
# ==========================================================

def dashboard():

    if len(students) == 0:
        print("\n❌ No Student Records Found.")
        return

    marks_matrix = np.array([student.marks for student in students])

    total_students = len(students)
    total_subjects = len(subjects)

    pass_count = np.count_nonzero(np.all(marks_matrix >= 40, axis=1))
    fail_count = total_students - pass_count

    overall_average = np.mean(marks_matrix)

    print("\n" + "=" * 60)
    print("                 DASHBOARD")
    print("=" * 60)

    print(f"👨‍🎓 Total Students : {total_students}")
    print(f"📚 Total Subjects : {total_subjects}")
    print(f"✅ Pass Students  : {pass_count}")
    print(f"❌ Fail Students  : {fail_count}")
    print(f"📊 Overall Average: {overall_average:.2f}")

    print("=" * 60)