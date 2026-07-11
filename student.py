import numpy as np

from models.student_model import Student
from file_handler import (
    load_students,
    save_students,
    load_subjects,
    add_subject,
    remove_subject
)

subjects = load_subjects()
students = load_students()

# ==========================================================
# ADD STUDENT
# ==========================================================

def add_student():

    print("\n" + "=" * 50)
    print("               ADD STUDENT")
    print("=" * 50)

    roll = input("Enter Roll Number : ").strip()

    # Duplicate Roll Number Check
    for student in students:
        if student.roll == roll:
            print("\n❌ Roll Number Already Exists.")
            return

    name = input("Enter Student Name : ").strip()

    marks = []

    for subject in subjects:

        while True:

            try:

                mark = float(input(f"Enter {subject} Marks (0-100): "))

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break

                else:
                    print("❌ Marks must be between 0 and 100.")

            except ValueError:
                print("❌ Please Enter Numbers Only.")

    new_student = Student(
        roll,
        name,
        marks
    )

    students.append(new_student)

    save_students(students)

    print("\n✅ Student Added Successfully.")


# ==========================================================
# VIEW STUDENTS
# ==========================================================

def view_students():

    if len(students) == 0:
        print("\n❌ No Student Records Found.")
        return

    print("\n" + "=" * 70)
    print("                    ALL STUDENTS")
    print("=" * 70)

    for student in students:

        print(f"\nRoll Number : {student.roll}")
        print(f"Name        : {student.name}")

        print("\nMarks")

        for subject, mark in zip(subjects, student.marks):
            print(f"{subject:<12}: {mark}")

        print("-" * 40)

        print(f"Total       : {student.total()}")
        print(f"Average     : {student.average():.2f}")
        print(f"Highest     : {student.highest()}")
        print(f"Lowest      : {student.lowest()}")
        print(f"Percentage  : {student.percentage():.2f}%")
        print(f"Grade       : {student.grade()}")
        print(f"Status      : {student.status()}")

        print("=" * 70)

        # ==========================================================
# SEARCH STUDENT
# ==========================================================

def search_student():

    if len(students) == 0:
        print("\n❌ No Student Records Found.")
        return

    roll = input("\nEnter Roll Number : ").strip()

    for student in students:

        if student.roll == roll:

            print("\n✅ Student Found")
            print("-" * 40)

            print(f"Roll Number : {student.roll}")
            print(f"Name        : {student.name}")

            print("\nMarks")

            for subject, mark in zip(subjects, student.marks):
                print(f"{subject:<12}: {mark}")

            print("-" * 40)

            print(f"Total       : {student.total()}")
            print(f"Average     : {student.average():.2f}")
            print(f"Highest     : {student.highest()}")
            print(f"Lowest      : {student.lowest()}")
            print(f"Percentage  : {student.percentage():.2f}%")
            print(f"Grade       : {student.grade()}")
            print(f"Status      : {student.status()}")

            return

    print("\n❌ Student Not Found.")


# ==========================================================
# UPDATE STUDENT
# ==========================================================

def update_student():

    if len(students) == 0:
        print("\n❌ No Student Records Found.")
        return

    roll = input("\nEnter Roll Number : ").strip()

    for student in students:

        if student.roll == roll:

            print("\n✅ Student Found")
            print("-" * 40)

            print(f"Roll Number : {student.roll}")
            print(f"Name        : {student.name}")

            print("\nCurrent Marks")

            for subject, mark in zip(subjects, student.marks):
                print(f"{subject:<12}: {mark}")

            print("\nEnter New Marks")

            new_marks = []

            for subject in subjects:

                while True:

                    try:

                        mark = float(input(f"{subject} (0-100): "))

                        if 0 <= mark <= 100:
                            new_marks.append(mark)
                            break

                        else:
                            print("❌ Marks must be between 0 and 100.")

                    except ValueError:
                        print("❌ Invalid Input.")

            student.marks = np.array(new_marks)

            save_students(students)

            print("\n✅ Student Updated Successfully.")

            return

    print("\n❌ Student Not Found.")


# ==========================================================
# DELETE STUDENT
# ==========================================================

def delete_student():

    if len(students) == 0:
        print("\n❌ No Student Records Found.")
        return

    roll = input("\nEnter Roll Number : ").strip()

    for index, student in enumerate(students):

        if student.roll == roll:

            print("\nStudent Found")
            print("-" * 40)

            print(f"Roll Number : {student.roll}")
            print(f"Name        : {student.name}")

            choice = input("\nDelete this student? (Y/N): ").strip().upper()

            if choice == "Y":

                students.pop(index)

                save_students(students)

                print("\n✅ Student Deleted Successfully.")

            else:

                print("\n❌ Delete Operation Cancelled.")

            return

    print("\n❌ Student Not Found.")

    # ==========================================================
# ADD NEW SUBJECT
# ==========================================================

def add_new_subject():

    global subjects

    print("\n" + "=" * 50)
    print("            ADD NEW SUBJECT")
    print("=" * 50)

    subject = input("Enter Subject Name : ").strip()

    if subject == "":
        print("❌ Subject Name Cannot Be Empty.")
        return

    if subject in subjects:
        print("❌ Subject Already Exists.")
        return

    add_subject(subject)

    subjects = load_subjects()

    print("\n✅ Subject Added Successfully.")


    # ==========================================================
# REMOVE SUBJECT
# ==========================================================

def remove_subject_menu():

    global subjects

    print("\n" + "=" * 50)
    print("           REMOVE SUBJECT")
    print("=" * 50)

    print("\nCurrent Subjects")

    for subject in subjects:
        print("-", subject)

    subject = input("\nEnter Subject Name : ").strip()

    if remove_subject(subject):

        subjects = load_subjects()

        print(f"\n✅ {subject} Removed Successfully.")

    else:

        print("\n❌ Subject Not Found.")

        # ==========================================================
# SORT STUDENTS
# ==========================================================

def sort_students():

    if len(students) == 0:
        print("\n❌ No Student Records Found.")
        return

    print("\n========== SORT STUDENTS ==========")
    print("1. Sort by Roll Number")
    print("2. Sort by Name")
    print("3. Sort by Percentage")

    choice = input("\nEnter Choice : ")

    if choice == "1":

        sorted_students = sorted(
            students,
            key=lambda student: int(student.roll)
        )

    elif choice == "2":

        sorted_students = sorted(
            students,
            key=lambda student: student.name.lower()
        )

    elif choice == "3":

        sorted_students = sorted(
            students,
            key=lambda student: student.percentage(),
            reverse=True
        )

    else:
        print("\n❌ Invalid Choice.")
        return

    print("\n" + "=" * 70)
    print("                SORTED STUDENTS")
    print("=" * 70)

    for student in sorted_students:

        print(f"\nRoll Number : {student.roll}")
        print(f"Name        : {student.name}")
        print(f"Percentage  : {student.percentage():.2f}%")
        print(f"Grade       : {student.grade()}")

        print("-" * 40)