#!/bin/bash

# Development start script with hot reload

echo "Starting FastAPI application in development mode..."

# Check if .env file exists
if [ ! -f .env ]; then
    echo "Warning: .env file not found. Copying from .env.example..."
    cp .env.example .env
fi

# Start with hot reload
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
