import re


def check_strength(password):
    score = 0
    feedback = []

    length = len(password)

    # Length scoring
    if length >= 16:
        score += 30
    elif length >= 12:
        score += 20
    elif length >= 8:
        score += 10
    else:
        feedback.append("Password is too short (minimum 8 recommended).")

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 15
    else:
        feedback.append("Add uppercase letters.")

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 15
    else:
        feedback.append("Add lowercase letters.")

    # Numbers
    if re.search(r"[0-9]", password):
        score += 15
    else:
        feedback.append("Add numbers.")

    # Symbols
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 15
    else:
        feedback.append("Add special characters.")

    # Repeated characters
    if re.search(r"(.)\1{2,}", password):
        score -= 10
        feedback.append("Avoid repeated characters.")

    # Sequential patterns
    sequences = ["123", "abc", "qwerty"]
    for seq in sequences:
        if seq in password.lower():
            score -= 10
            feedback.append("Avoid sequential patterns.")
            break

    # Limit score
    score = max(0, min(score, 100))

    return score, feedback


def strength_level(score):
    if score < 40:
        return "Weak"
    elif score < 70:
        return "Moderate"
    elif score < 90:
        return "Strong"
    else:
        return "Very Strong"
