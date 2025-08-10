import re

def check_password_strength(password: str) -> bool:
    # Minimum length check
    if len(password) < 8:
        return False

    # Uppercase and lowercase check
    if not re.search(r'[A-Z]', password):
        return False
    if not re.search(r'[a-z]', password):
        return False

    # Digit check
    if not re.search(r'\d', password):
        return False

    # Special character check
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return False

    return True


if __name__ == "__main__":
    password = input("Enter your password: ")
    if check_password_strength(password):
        print("Strong password! Your password meets all security requirements.")
    else:
        print("Weak password! Please ensure it:")
        print("- Has at least 8 characters")
        print("- Contains both uppercase and lowercase letters")
        print("- Includes at least one digit (0-9)")
        print("- Includes at least one special character (!@#$%^&*(),.?\":{}|<>)")
