# Storytelling with Graphs

import matplotlib.pyplot as plt

# Sample Data
categories = ['AI', 'Cloud', 'Python', 'Data Science', 'Cyber Security']
students = [40, 30, 50, 35, 25]

# ===== BAR CHART =====
plt.figure(figsize=(6, 4))
plt.bar(categories, students)
plt.title("Students Interested in Different Technologies")
plt.xlabel("Technologies")
plt.ylabel("Number of Students")
plt.show()

# ===== PIE CHART =====
plt.figure(figsize=(6, 6))
plt.pie(students, labels=categories, autopct='%1.1f%%')
plt.title("Technology Interest Distribution")
plt.show()

# ===== HISTOGRAM =====
marks = [45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 78, 88, 67, 72]

plt.figure(figsize=(6, 4))
plt.hist(marks, bins=5)
plt.title("Student Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

# ===== DATA STORY =====
print("\n===== DATA STORY =====")

print("1. Python has the highest student interest among all technologies.")
print("2. Cyber Security has the lowest student participation.")
print("3. The pie chart shows that AI and Python together occupy a major share.")
print("4. The histogram indicates most students scored between 60 and 90 marks.")
print("5. The graphs help understand trends and make data easier to analyze.")