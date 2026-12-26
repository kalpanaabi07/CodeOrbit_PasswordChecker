import string


def check_password(password):
    score = 0
    tips = []

    if len(password) >= 8:
        score += 1
    else:
        tips.append("Use at least 8 characters.")
    if len(password) >= 12:
        score += 1

    if any(c.isupper() for c in password):
        score += 1
    else:
        tips.append("Add at least one uppercase letter (A-Z).")

    if any(c.islower() for c in password):
        score += 1
    else:
        tips.append("Add at least one lowercase letter (a-z).")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        tips.append("Add at least one number (0-9).")

    if any(c in string.punctuation for c in password):
        score += 1
    else:
        tips.append("Add at least one special character (!@#$%^&*).")

    return score, tips


def main():
    print("=== Password Strength Checker ===")
    while True:
        password = input("\nEnter a password (or 'q' to quit): ")
        if password.lower() == "q":
            print("Bye!")
            break

        score, tips = check_password(password)

        if score <= 3:
            strength = "WEAK"
        elif score <= 5:
            strength = "MEDIUM"
        else:
            strength = "STRONG"

        print(f"Strength: {strength} (score {score}/6)")

        if tips:
            print("How to improve:")
            for tip in tips:
                print(" -", tip)
        else:
            print("Great! Your password is strong.")


if __name__ == "__main__":
    main()