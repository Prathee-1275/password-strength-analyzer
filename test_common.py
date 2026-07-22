from app.core.common_password import is_common_password

passwords = [
    "password",
    "Hello@123",
    "123456"
]

for password in passwords:
    print(password, "=>", is_common_password(password))