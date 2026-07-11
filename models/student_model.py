import numpy as np


class Student:

    def __init__(self, roll, name, marks):

        self.roll = roll
        self.name = name
        self.marks = np.array(marks, dtype=float)


    # Total Marks
    def total(self):
        return np.sum(self.marks)


    # Average Marks
    def average(self):
        return np.mean(self.marks)


    # Highest Marks
    def highest(self):
        return np.max(self.marks)


    # Lowest Marks
    def lowest(self):
        return np.min(self.marks)


    # Percentage
    def percentage(self):

        total_marks = len(self.marks) * 100

        return (self.total() / total_marks) * 100


    # Grade
    def grade(self):

        per = self.percentage()

        if per >= 90:
            return "A+"

        elif per >= 80:
            return "A"

        elif per >= 70:
            return "B"

        elif per >= 60:
            return "C"

        elif per >= 50:
            return "D"

        else:
            return "F"


    # Pass / Fail
    def status(self):

        if np.all(self.marks >= 40):
            return "PASS"

        return "FAIL"