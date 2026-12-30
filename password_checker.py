"""Local password feedback tool (not a security guarantee)."""
from getpass import getpass

COMMON = {"password", "password123", "123456", "12345678", "123456789",
          "qwerty", "letmein", "admin", "welcome", "iloveyou", "password1"}


def assess(password):
    """Return a heuristic rating and actionable suggestions."""
    if not password or password.isspace():
        raise ValueError("Enter a non-blank password.")
    tips = []
    if password.casefold() in COMMON or len(set(password)) == 1:
        return "Weak", ["Avoid common passwords and repeated characters."]
    if len(password) < 15:
        tips.append("Use at least 15 characters.")
    if len(set(password)) < 6:
        tips.append("Avoid excessive repetition.")
    if any(pattern in password.casefold()
           for pattern in ("123456", "abcdef", "qwerty", "password")):
        tips.append("Avoid predictable words and sequences.")
    if len(password) < 8 or len(set(password)) < 4:
        rating = "Weak"
    elif tips:
        rating = "Moderate"
    else:
        rating = "Strong (heuristic)"
    return rating, tips


def main():
    print("Password Strength Checker")
    print("Use a sample password, not an actual account password.")
    try:
        while True:
            password = getpass("Sample password (empty to quit): ")
            if password == "":
                break
            try:
                rating, tips = assess(password)
                print("Rating:", rating)
                for tip in tips:
                    print("-", tip)
                print("Use unique passwords and a password manager.")
                print("This check cannot detect all compromised passwords.")
            except ValueError as error:
                print(error)
    except (EOFError, KeyboardInterrupt):
        print()
    print("Goodbye!")


if __name__ == "__main__":
    main()
