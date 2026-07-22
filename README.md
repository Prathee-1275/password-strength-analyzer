# Password Strength Analyzer API

A FastAPI-based Password Strength Analyzer that evaluates password security using multiple checks.

## Features

- Password length validation
- Uppercase, lowercase, digit, and special character checks
- Entropy calculation
- Common password detection
- Password strength scoring
- FastAPI REST API
- Interactive Swagger documentation

## Technologies

- Python
- FastAPI
- Pydantic
- Uvicorn

## Installation

```bash
git clone https://github.com/prathee1275/password-strength-analyzer.git
cd password-strength-analyzer
pip install -r requirements.txt
uvicorn app.main:app --reload