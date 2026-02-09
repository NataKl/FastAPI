@echo off
REM Start script for FastAPI application on Windows

echo Starting FastAPI application...

REM Check if .env file exists
if not exist .env (
    echo Warning: .env file not found. Copying from .env.example...
    copy .env.example .env
)

REM Start the application
uvicorn app.main:app --host 0.0.0.0 --port 8000
