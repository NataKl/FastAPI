#!/bin/bash

# Build Docker image

echo "Building Docker image..."
docker build -t fastapi-app:latest .

echo "Docker image built successfully!"
echo "Run with: docker-compose up -d"
