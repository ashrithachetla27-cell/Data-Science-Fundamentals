"""
Data Science Fundamentals - Beginner Practice Project
This project demonstrates Python basics, data types, simple data analysis,
statistical foundations, and basic good practices.
"""

# Sample student marks (quantitative data)
student_marks = [78, 85, 92, 65, 85, 74, 90, 81]

# Python data types
student_name = "Asha"          # string
student_age = 20               # integer
attendance_percentage = 88.5   # float
submitted_assignment = True    # boolean

print("DATA SCIENCE FUNDAMENTALS")
print("-------------------------")
print("Student:", student_name)
print("Age:", student_age)
print("Attendance:", attendance_percentage)
print("Assignment submitted:", submitted_assignment)

# Basic calculations
total = sum(student_marks)
count = len(student_marks)
mean = total / count

# Median: sort values and select the middle
sorted_marks = sorted(student_marks)
middle = count // 2
if count % 2 == 0:
    median = (sorted_marks[middle - 1] + sorted_marks[middle]) / 2
else:
    median = sorted_marks[middle]

# Mode: most frequent value (without external libraries)
frequency = {}
for mark in student_marks:
    frequency[mark] = frequency.get(mark, 0) + 1
highest_frequency = max(frequency.values())
modes = [mark for mark, freq in frequency.items() if freq == highest_frequency]

print("\nSTATISTICAL SUMMARY")
print("-------------------")
print("Marks:", student_marks)
print("Mean:", round(mean, 2))
print("Median:", median)
print("Mode(s):", modes)

# Conditional statement
if mean >= 40:
    print("\nResult: Average mark is at or above the pass benchmark.")
else:
    print("\nResult: Average mark is below the pass benchmark.")

# A reusable function
def calculate_percentage(part, whole):
    """Return a percentage, safely handling a zero denominator."""
    if whole == 0:
        return 0
    return (part / whole) * 100

print("Percentage of students scoring 75 or more:",
      round(calculate_percentage(sum(1 for m in student_marks if m >= 75),
                                 len(student_marks)), 2), "%")

# Good practice: clear names, comments, reusable functions, and input checks.
