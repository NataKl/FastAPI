#!/bin/bash

# Run application with Docker Compose

echo "Starting application with Docker Compose..."

# Check if .env file exists
if [ ! -f .env ]; then
    echo "Warning: .env file not found. Copying from .env.example..."
    cp .env.example .env
fi

# Start containers
docker-compose up -d

echo "Application started!"
echo "Access at: http://localhost:8000"
echo "API docs at: http://localhost:8000/docs"
