from app.core.entropy import calculate_entropy


passwords = [
    "hello",
    "Hello123",
    "Hello@123",
    "G7#kP9!xLm2@"
]


for password in passwords:
    result = calculate_entropy(password)

    print(password, "=", result, "bits")