import re

emailRegex = re.compile(r"[^@]+@[^@]+\.[^@]+")
passwordRegex = re.compile(
    r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*#?&])[A-Za-z\d@$!%*#?&]{8,}$"
)

def is_valid_name(name, min_len=3, max_len=25):
    return min_len <= len(name) <= max_len

print("Register your account with us.")

while True:
    try:
        email = input("Enter your Email address: ")
        fullname = input("Enter your full name: ")
        password = input("Enter password: ")
    except Exception:
        print("Error reading input")
        continue

    emailValid = emailRegex.match(email)
    passwordValid = passwordRegex.match(password)
    nameValid = is_valid_name(fullname)

    if not emailValid:
        print("\nInvalid Email")
    if not passwordValid:
        print("\nInvalid Password: \n1 lowercase\n1 uppercase\n1 symbol\n1 number\nMinimum 8 characters total")
    if not nameValid:
        print("\nName must be between 3 and 25 characters")

    if emailValid and passwordValid and nameValid:
        print("\nRegistered Successfully")
        break

