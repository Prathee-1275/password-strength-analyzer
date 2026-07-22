import math


def calculate_entropy(password: str) -> float:
    """
    Calculate password entropy in bits.
    """

    pool_size = 0

    if any(character.islower() for character in password):
        pool_size += 26

    if any(character.isupper() for character in password):
        pool_size += 26

    if any(character.isdigit() for character in password):
        pool_size += 10

    special_characters = "!@#$%^&*()-_=+"

    if any(character in special_characters for character in password):
        pool_size += len(special_characters)

    if pool_size == 0:
        return 0

    entropy = len(password) * math.log2(pool_size)

    return round(entropy, 2)