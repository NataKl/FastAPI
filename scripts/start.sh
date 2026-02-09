#!/bin/bash

# Start script for FastAPI application

echo "Starting FastAPI application..."

# Check if .env file exists
if [ ! -f .env ]; then
    echo "Warning: .env file not found. Copying from .env.example..."
    cp .env.example .env
fi

# Start the application
uvicorn app.main:app --host 0.0.0.0 --port 8000
