
import getpass
import string

def check_password(password):

    score = 0

    if len(password) >= 12:
        score += 1

    if any(c.isupper() for c in password):
        score += 1

    if any(c.islower() for c in password):
        score += 1

    if any(c.isdigit() for c in password):
        score += 1

    if any(c in string.punctuation for c in password):
        score += 1

    print("\nPassword Score:", score, "/5")

    if score <= 2:
        print("Strength: WEAK")
    elif score <= 4:
        print("Strength: MODERATE")
    else:
        print("Strength: STRONG")


print("===== PASSWORD CHECKER =====")

password = getpass.getpass("Enter a test password: ")

check_password(password)
