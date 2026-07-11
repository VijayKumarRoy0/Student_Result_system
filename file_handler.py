import csv
from models.student_model import Student

STUDENT_FILE = "data/students.csv"
SUBJECT_FILE = "data/subjects.csv"


# ==========================
# Load Subjects
# ==========================

def load_subjects():

    subjects = []

    try:
        with open(SUBJECT_FILE, "r") as file:

            reader = csv.reader(file)

            for row in reader:

                if row:
                    subjects.append(row[0])

    except FileNotFoundError:
        print("subjects.csv file not found.")

    return subjects


# ==========================
# Save Students
# ==========================

def save_students(students):

    subjects = load_subjects()

    with open(STUDENT_FILE, "w", newline="") as file:

        writer = csv.writer(file)

        header = ["Roll", "Name"] + subjects
        writer.writerow(header)

        for student in students:

            row = [
                student.roll,
                student.name
            ] + student.marks.tolist()

            writer.writerow(row)


# ==========================
# Load Students
# ==========================

# ==========================================================
# LOAD STUDENTS
# ==========================================================

def load_students():

    students = []

    try:

        with open(STUDENT_FILE, "r", newline="", encoding="utf-8") as file:

            reader = csv.reader(file)

            next(reader, None)      # Skip Header

            for row in reader:

                # Empty row skip
                if not row:
                    continue

                roll = row[0]
                name = row[1]

                marks = []

                for mark in row[2:]:

                    if mark.strip() == "":
                        marks.append(0.0)
                    else:
                        marks.append(float(mark))

                student = Student(
                    roll,
                    name,
                    marks
                )

                students.append(student)

    except FileNotFoundError:
        pass

    return students
    # ==========================================================
# ADD SUBJECT
# ==========================================================

import csv

def add_subject(subject_name):

    # Add subject to subjects.csv
    with open(SUBJECT_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([subject_name])

    # Update students.csv
    with open(STUDENT_FILE, "r", newline="", encoding="utf-8") as file:
        rows = list(csv.reader(file))

    rows[0].append(subject_name)

    for i in range(1, len(rows)):
        rows[i].append("0")

    with open(STUDENT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

        # ==========================================================
# REMOVE SUBJECT
# ==========================================================

def remove_subject(subject_name):

    import csv

    # Read Subjects
    with open(SUBJECT_FILE, "r") as file:
        subjects = [row[0] for row in csv.reader(file) if row]

    if subject_name not in subjects:
        return False

    subject_index = subjects.index(subject_name)

    # Rewrite subjects.csv
    subjects.remove(subject_name)

    with open(SUBJECT_FILE, "w", newline="") as file:
        writer = csv.writer(file)

        for subject in subjects:
            writer.writerow([subject])

    # Update students.csv
    rows = []

    with open(STUDENT_FILE, "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

    # Header
    del rows[0][subject_index + 2]

    # Students
    for i in range(1, len(rows)):
        del rows[i][subject_index + 2]

    with open(STUDENT_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    return True