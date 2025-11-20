import string

def check_password_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if any(char.isdigit() for char in password):
        score += 1
    if any(char.islower() for char in password) and any(char.isupper() for char in password):
        score += 1
    if any(char in string.punctuation for char in password):
        score += 1

    if score <= 1:
        return "Weak"
    elif score == 2:
        return "Moderate"
    else:
        return "Strong"


password = input("Enter a password to check: ")
print("Password strength:", check_password_strength(password))
