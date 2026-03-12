import string

def check_password_strength(password: str) -> str:
    length_ok = len(password) >= 8
    has_upper = any(ch.isupper() for ch in password)
    has_lower = any(ch.islower() for ch in password)
    has_digit = any(ch.isdigit() for ch in password)
    has_special = any(ch in string.punctuation for ch in password)
    criteria = [length_ok, has_upper, has_lower, has_digit, has_special]
    score = sum(criteria)
    if score == 5:
        return "Strong"
    elif score >= 3:
        return "Moderate"
    else:
        return "Weak"

if __name__ == '__main__':
    user_password = input("Enter a password to check its strength: ")
    strength = check_password_strength(user_password)
    print(f"Password strength: {strength}")