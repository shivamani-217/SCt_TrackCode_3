import string

def check_password_strength(password):
    score = 0
    feedback = []

    # Length check
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    # Uppercase check
    if any(ch.isupper() for ch in password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    # Lowercase check
    if any(ch.islower() for ch in password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    # Digit check
    if any(ch.isdigit() for ch in password):
        score += 1
    else:
        feedback.append("Include at least one number.")

    # Symbol check
    if any(ch in string.punctuation for ch in password):
        score += 1
    else:
        feedback.append("Include at least one special character (e.g., !@#$%).")

    # Strength classification
    if score == 5:
        strength = "Strong"
    elif score >= 3:
        strength = "Medium"
    else:
        strength = "Weak"

    return strength, feedback


# Example usage
pw = input("Enter a password: ")
strength, tips = check_password_strength(pw)
print("Password strength:", strength)
if tips:
    print("Suggestions to improve:")
    for tip in tips:
        print("-", tip)
