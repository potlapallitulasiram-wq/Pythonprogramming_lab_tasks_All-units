
from .attendance import attendance_percentage
from .grades import calculate_grade

__all__ = ["attendance_percentage", "calculate_grade"]


def attendance_percentage(present_days, total_days):
    if total_days <= 0:
        raise ValueError("Total days must be greater than zero.")
    return round((present_days / total_days) * 100, 2)



def calculate_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    return "D"


# File: Unit-5C_Task-3_Custom_Package.py
# Task: Implement a Python program to create a custom package with multiple modules

from school_pkg import attendance_percentage, calculate_grade

att = attendance_percentage(88, 100)
grade = calculate_grade(84)

print(f"Attendance: {att}%")
print(f"Grade for 84 marks: {grade}")