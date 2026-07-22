def check_length(password: str) -> bool:
    """
    Check if password has minimum required length.
    """
    return len(password) >= 8
def check_uppercase(password: str) -> bool:
    """
    Check if password contains an uppercase letter.
    """
    return any(character.isupper() for character in password)
def check_lowercase(password: str) -> bool:
    """
    Check if password contains a lowercase letter.
    """
    return any(character.islower() for character in password)
def check_digit(password: str) -> bool:
    """
    Check if password contains a number.
    """
    return any(character.isdigit() for character in password)
def check_special(password: str) -> bool:
    """
    Check if password contains special characters.
    """
    special_characters = "!@#$%^&*()-_=+"

    return any(
        character in special_characters
        for character in password
    )