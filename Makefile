.PHONY: help install dev run docker-build docker-up docker-down docker-logs test clean

help:
	@echo "FastAPI Template - Available commands:"
	@echo "  make install      - Install dependencies"
	@echo "  make dev          - Run in development mode with hot reload"
	@echo "  make run          - Run in production mode"
	@echo "  make docker-build - Build Docker image"
	@echo "  make docker-up    - Start with Docker Compose"
	@echo "  make docker-down  - Stop Docker containers"
	@echo "  make docker-logs  - View Docker logs"
	@echo "  make test         - Run tests"
	@echo "  make clean        - Clean up cache and temp files"

install:
	pip install -r requirements.txt

dev:
	@if [ ! -f .env ]; then cp .env.example .env; fi
	uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

run:
	@if [ ! -f .env ]; then cp .env.example .env; fi
	uvicorn app.main:app --host 0.0.0.0 --port 8000

docker-build:
	docker build -t fastapi-app:latest .

docker-up:
	@if [ ! -f .env ]; then cp .env.example .env; fi
	docker-compose up -d

docker-down:
	docker-compose down

docker-logs:
	docker-compose logs -f

docker-dev:
	@if [ ! -f .env ]; then cp .env.example .env; fi
	docker-compose -f docker-compose.dev.yml up

test:
	pytest

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf .pytest_cache
	rm -rf .coverage
	rm -rf htmlcov
