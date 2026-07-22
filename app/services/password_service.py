from app.core.checker import (
    check_length,
    check_uppercase,
    check_lowercase,
    check_digit,
    check_special,
)

from app.core.entropy import calculate_entropy
from app.core.common_password import is_common_password
from app.models.password import PasswordReport


def analyze_password(password: str) -> PasswordReport:
    """
    Analyze password security and return a detailed report.
    """

    # Basic security checks
    length = check_length(password)
    uppercase = check_uppercase(password)
    lowercase = check_lowercase(password)
    digit = check_digit(password)
    special = check_special(password)

    # Entropy calculation
    entropy = calculate_entropy(password)

    # Common password check
    common_password = is_common_password(password)

    # Calculate score
    score = sum([
        length,
        uppercase,
        lowercase,
        digit,
        special
    ])

    # Penalize common passwords
    if common_password:
        score = max(0, score - 2)

    # Determine password strength
    if score <= 2:
        strength = "Weak"
    elif score == 3:
        strength = "Medium"
    elif score == 4:
        strength = "Strong"
    else:
        strength = "Very Strong"

    # Return report
    return PasswordReport(
        length=length,
        uppercase=uppercase,
        lowercase=lowercase,
        digit=digit,
        special=special,
        common_password=common_password,
        score=score,
        strength=strength,
        entropy=entropy
    )