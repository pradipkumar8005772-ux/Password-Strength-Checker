def check_password(password):
    score = 0
    suggestions = []

    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    if any(c.isupper() for c in password):
        score += 1
    else:
        suggestions.append("Add an uppercase letter.")

    if any(c.islower() for c in password):
        score += 1
    else:
        suggestions.append("Add a lowercase letter.")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        suggestions.append("Add a number.")

    if any(not c.isalnum() for c in password):
        score += 1
    else:
        suggestions.append("Add a special character.")

    if score == 5:
        print("Strong Password")
    elif score >= 3:
        print("Moderate Password")
    else:
        print("Weak Password")

    for item in suggestions:
        print("-", item)


print("PASSWORD STRENGTH CHECKER")
password = input("Enter password: ")
check_password(password)
