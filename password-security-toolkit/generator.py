import secrets
import string


def generate_password(length=12,
                      use_upper=True,
                      use_lower=True,
                      use_digits=True,
                      use_symbols=True):

    if length < 4 or length > 64:
        raise ValueError("Password length must be between 4 and 64")

    character_pool = ""
    password = []

    if use_upper:
        character_pool += string.ascii_uppercase
        password.append(secrets.choice(string.ascii_uppercase))

    if use_lower:
        character_pool += string.ascii_lowercase
        password.append(secrets.choice(string.ascii_lowercase))

    if use_digits:
        character_pool += string.digits
        password.append(secrets.choice(string.digits))

    if use_symbols:
        character_pool += string.punctuation
        password.append(secrets.choice(string.punctuation))

    if not character_pool:
        raise ValueError("At least one character type must be selected")

    for _ in range(length - len(password)):
        password.append(secrets.choice(character_pool))

    secrets.SystemRandom().shuffle(password)

    return ''.join(password)
