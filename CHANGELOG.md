# Changelog

Все значимые изменения в этом проекте будут документированы в этом файле.

Формат основан на [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
и этот проект следует [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-02-07

### Added
- Начальная версия FastAPI приложения
- REST API с CRUD операциями для items
- Health check endpoint
- Dockerfile для production
- Dockerfile.dev для разработки
- Docker Compose конфигурации
- Nginx конфигурация для reverse proxy
- Конфигурация через переменные окружения
- CORS middleware
- Автоматическая документация API (Swagger UI, ReDoc)
- Примеры тестов с pytest
- Makefile для удобного управления
- Скрипты запуска для Windows и Linux
- Подробная документация (README, DEPLOY, CONTRIBUTING)
- CI/CD примеры
- Конфигурация для code quality инструментов (black, flake8, mypy)
- .gitignore и .dockerignore
- Структурированная архитектура приложения
- Примеры эндпоинтов с валидацией через Pydantic

### Security
- Настройки безопасности через переменные окружения
- JWT токены support (шаблон)
- Non-root пользователь в Docker контейнере
- Health check в Docker

## [Unreleased]

### Planned
- Подключение базы данных (PostgreSQL)
- Аутентификация и авторизация
- Rate limiting
- Кэширование с Redis
- WebSocket support
- Celery для фоновых задач
- Мониторинг с Prometheus
- Логирование с ELK stack
- Миграции баз данных с Alembic
- Admin панель

---

Формат:
- `Added` - новые функции
- `Changed` - изменения в существующей функциональности
- `Deprecated` - функции которые скоро будут удалены
- `Removed` - удаленные функции
- `Fixed` - исправленные баги
- `Security` - изменения связанные с безопасностью
