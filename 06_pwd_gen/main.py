import string
import secrets

def contains_upper(password: str) -> bool:
    for char in password:
        if char.isupper():
            return True
    return False

def contains_lower(password: str) -> bool:
    for char in password:
        if char.islower():
            return True
    return False

def contains_number(password: str) -> bool:
    for char in password:
        if char.isdigit():
            return True
    return False

def contains_special(password: str) -> bool:
    special_characters = string.punctuation
    for char in password:
        if char in special_characters:
            return True
    return False

def is_valid_password(password: str) -> bool:
    if len(password) < 8:
        return False
    if not contains_upper(password):
        return False
    if not contains_lower(password):
        return False
    if not contains_number(password):
        return False
    if not contains_special(password):
        return False
    return True

def generate_password(length: int) -> str:
    if length < 8:
        raise ValueError("Password length must be at least 8 characters.")
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(secrets.choice(characters) for _ in range(length))
    return password 