# Student Data Manager

# Dictionary to store student data
students = {}

# Input data for 5 students
for i in range(1, 6):
    print(f"\nEnter details for Student {i}")

    name = input("Enter student name: ")
    marks = float(input("Enter student marks: "))

    students[name] = marks

# Finding topper
topper = max(students, key=students.get)
top_marks = students[topper]

# Calculating class average
average = sum(students.values()) / len(students)

# Function to assign grades
def assign_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 75:
        return "A"
    elif marks >= 60:
        return "B"
    elif marks >= 40:
        return "C"
    else:
        return "Fail"

# Display student details with grades
print("\n===== STUDENT REPORT =====")

for name, marks in students.items():
    grade = assign_grade(marks)
    print(f"Name: {name} | Marks: {marks} | Grade: {grade}")

# Display topper and average
print("\n===== CLASS SUMMARY =====")
print(f"Topper: {topper} with {top_marks} marks")
print(f"Class Average: {average:.2f}")