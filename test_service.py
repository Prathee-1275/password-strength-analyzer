from app.services.password_service import analyze_password


password = "Hello@123"


report = analyze_password(password)


print(report)