# Strong Password Authentication System in Python

import re

# Function to check password strength
def check_password_strength(password):
    strength = []

    # Minimum length check
    if len(password) >= 8:
        strength.append("Length OK")
    else:
        return False, "Password must be at least 8 characters long."

    # Uppercase check
    if re.search(r"[A-Z]", password):
        strength.append("Uppercase OK")
    else:
        return False, "Password must contain at least one uppercase letter."

    # Lowercase check
    if re.search(r"[a-z]", password):
        strength.append("Lowercase OK")
    else:
        return False, "Password must contain at least one lowercase letter."

    # Digit check
    if re.search(r"[0-9]", password):
        strength.append("Digit OK")
    else:
        return False, "Password must contain at least one number."

    # Special character check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength.append("Special Character OK")
    else:
        return False, "Password must contain at least one special character."

    return True, "Strong Password Created Successfully!"


# Main Program
print("===== PASSWORD AUTHENTICATION SYSTEM =====")

# User registration
username = input("Create Username: ")
password = input("Create Password: ")

# Validate password
valid, message = check_password_strength(password)

if valid:
    print(message)

    # Login authentication
    print("\n===== LOGIN SYSTEM =====")

    login_username = input("Enter Username: ")
    login_password = input("Enter Password: ")

    if login_username == username and login_password == password:
        print("Login Successful! Access Granted.")
    else:
        print("Invalid Username or Password.")
else:
    print("Error:", message)