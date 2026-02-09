@echo off
REM Development start script with hot reload for Windows

echo Starting FastAPI application in development mode...

REM Check if .env file exists
if not exist .env (
    echo Warning: .env file not found. Copying from .env.example...
    copy .env.example .env
)

REM Start with hot reload
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
