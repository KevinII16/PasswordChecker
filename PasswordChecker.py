import re
def check_password(password):
    """
    Checks the strength of the given password based on:
    - Length (7 to 20 characters)
    - Contains at least one lowercase letter
    - Contains at least one uppercase letter
    - Contains at least one digit
    - Contains at least one special character

    Prints feedback and password strength rating.
    """
    score = 0
    if len(password) <7:
        return "Password is too short"
    if len(password) > 20:
        return "Password is too long"
    if re.search (r"[a-z]", password):
        score += 1
    else:
        print("Password must contain at least one lowercase letter")
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        print("Password must contain at least one uppercase letter")
    if re.search(r"[0-9]", password):
        score += 1
    else:
        print("Password must contain at least one digit")
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    if score == 4:
        print("Your password is strong")
    elif score ==3:
        print("Your password is Alright but could be stronger")
    else:
        print("Your password is weak, please make it stronger")
password = input("Enter your password: ")
check_password(password)

        
    