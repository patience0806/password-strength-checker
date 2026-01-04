def check_password_strength(password):
    strength = 0

    if len(password) >= 8:
        strength += 1
    if any(char.isupper() for char in password):
        strength += 1
    if any(char.islower() for char in password):
        strength += 1
    if any(char.isdigit() for char in password):
        strength += 1
    if any(char in "!@#$%^&*()" for char in password):
        strength += 1

    if strength <= 2:
        return "Weak password"
    elif strength == 3:
        return "Moderate password"
    else:
        return "Strong password"


password = input("Enter a password: ")
print(check_password_strength(password))
