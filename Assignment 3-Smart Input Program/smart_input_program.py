# Smart Input Program

# Taking user input
name = input("Enter your name: ")
age = int(input("Enter your age: "))
hobby = input("Enter your hobby: ")

# Categorizing age using conditionals
if age < 13:
    category = "Child"
elif age < 20:
    category = "Teenager"
elif age < 60:
    category = "Adult"
else:
    category = "Senior Citizen"

# Printing personalized message
print("\n===== PERSONALIZED MESSAGE =====")
print(f"Hello {name}!")
print(f"You are classified as an {category}.")
print(f"It's great to know that your hobby is {hobby}. Keep enjoying it!")