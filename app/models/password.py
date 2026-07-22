from pydantic import BaseModel


class PasswordRequest(BaseModel):
    password: str


class PasswordReport(BaseModel):
    length: bool
    uppercase: bool
    lowercase: bool
    digit: bool
    special: bool
    common_password: bool
    score: int
    strength: str
    entropy: float