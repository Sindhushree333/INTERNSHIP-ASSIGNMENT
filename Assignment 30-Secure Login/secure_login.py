# Secure Login System using Hashed Passwords and JWT

import hashlib
import jwt
import datetime

# Secret key for JWT
SECRET_KEY = "mysecretkey"

# Dictionary to store users
users = {}

# Function to hash password
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Signup function
def signup():
    username = input("Create Username: ")
    password = input("Create Password: ")

    # Hashing password
    hashed_password = hash_password(password)

    # Store user
    users[username] = hashed_password

    print("\nSignup Successful!")

# Login function
def login():
    username = input("Enter Username: ")
    password = input("Enter Password: ")

    hashed_password = hash_password(password)

    # Check credentials
    if username in users and users[username] == hashed_password:

        # Create JWT token
        token = jwt.encode(
            {
                "username": username,
                "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=30)
            },
            SECRET_KEY,
            algorithm="HS256"
        )

        print("\nLogin Successful!")
        print("JWT Token:")
        print(token)

    else:
        print("\nInvalid Username or Password")

# Main program
print("===== SECURE LOGIN SYSTEM =====")

while True:

    print("\n1. Signup")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        signup()

    elif choice == "2":
        login()

    elif choice == "3":
        print("Exiting Program...")
        break

    else:
        print("Invalid Choice")