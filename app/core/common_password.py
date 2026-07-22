from pathlib import Path


PASSWORD_FILE = Path("data/common_passwords.txt")


def is_common_password(password: str) -> bool:
    """
    Check whether password exists in common password list.
    """

    if not PASSWORD_FILE.exists():
        return False

    with open(PASSWORD_FILE, "r") as file:
        common_passwords = {
            line.strip().lower()
            for line in file
        }

    return password.lower() in common_passwords
