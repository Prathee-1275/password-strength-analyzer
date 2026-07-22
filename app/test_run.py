from core.checker import (
    check_length,
    check_uppercase,
    check_lowercase,
    check_digit,
    check_special
)


password = "Hello@123"


print("Length:", check_length(password))
print("Uppercase:", check_uppercase(password))
print("Lowercase:", check_lowercase(password))
print("Digit:", check_digit(password))
print("Special:", check_special(password))