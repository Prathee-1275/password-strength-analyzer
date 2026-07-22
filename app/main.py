from fastapi import FastAPI
from app.models.password import PasswordRequest, PasswordReport
from app.services.password_service import analyze_password

app = FastAPI(
    title="Password Strength Analyzer API",
    version="1.0.0",
    description="Analyze password strength using multiple security checks."
)


@app.get("/")
def root():
    return {"message": "Password Strength Analyzer API is running!"}


@app.post("/analyze", response_model=PasswordReport)
def analyze(request: PasswordRequest):
    return analyze_password(request.password)