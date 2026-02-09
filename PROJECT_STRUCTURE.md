# Структура проекта FastAPI Template

## 📂 Полная структура

```
FastAPI/
│
├── 📁 app/                          # Основное приложение
│   ├── __init__.py
│   ├── main.py                      # Точка входа приложения
│   │
│   ├── 📁 api/                      # API endpoints
│   │   └── 📁 v1/                   # API версия 1
│   │       ├── __init__.py
│   │       ├── api.py               # Главный роутер API
│   │       └── 📁 endpoints/        # Эндпоинты
│   │           ├── __init__.py
│   │           ├── health.py        # Health check
│   │           └── items.py         # CRUD для items
│   │
│   └── 📁 core/                     # Ядро приложения
│       ├── __init__.py
│       └── config.py                # Конфигурация и настройки
│
├── 📁 tests/                        # Тесты
│   ├── __init__.py
│   └── test_main.py                 # Тесты для основных функций
│
├── 📁 scripts/                      # Скрипты для запуска
│   ├── start.sh                     # Запуск (Linux/Mac)
│   ├── start-dev.sh                 # Запуск dev режим (Linux/Mac)
│   ├── start.bat                    # Запуск (Windows)
│   ├── start-dev.bat                # Запуск dev режим (Windows)
│   ├── docker-build.sh              # Сборка Docker образа
│   └── docker-run.sh                # Запуск с Docker
│
├── 📄 Dockerfile                    # Production Docker образ
├── 📄 Dockerfile.dev                # Development Docker образ
├── 📄 docker-compose.yml            # Production compose
├── 📄 docker-compose.dev.yml        # Development compose
├── 📄 nginx.conf                    # Nginx конфигурация
│
├── 📄 requirements.txt              # Python зависимости
├── 📄 requirements-dev.txt          # Зависимости для разработки
├── 📄 uvicorn.config.py             # Конфигурация Uvicorn
│
├── 📄 .env.example                  # Пример переменных окружения
├── 📄 .gitignore                    # Git ignore правила
├── 📄 .dockerignore                 # Docker ignore правила
├── 📄 .flake8                       # Flake8 конфигурация
├── 📄 pyproject.toml                # Конфигурация проекта (black, isort, mypy)
├── 📄 pytest.ini                    # Pytest конфигурация
│
├── 📄 Makefile                      # Команды для управления проектом
│
├── 📄 README.md                     # Основная документация
├── 📄 QUICKSTART.md                 # Быстрый старт
├── 📄 DEPLOY.md                     # Руководство по деплою
├── 📄 CONTRIBUTING.md               # Руководство для контрибьюторов
├── 📄 CHANGELOG.md                  # История изменений
├── 📄 LICENSE                       # MIT License
└── 📄 PROJECT_STRUCTURE.md          # Этот файл
```

## 📝 Описание основных компонентов

### Приложение (app/)

#### `main.py`
- Создание FastAPI приложения
- Настройка CORS middleware
- Подключение роутеров
- Startup/shutdown события

#### `core/config.py`
- Настройки приложения через Pydantic Settings
- Переменные окружения
- Валидация конфигурации

#### `api/v1/api.py`
- Главный роутер для API v1
- Подключение всех endpoints

#### `api/v1/endpoints/`
- **health.py** - Health check и root endpoint
- **items.py** - CRUD операции для items
  - GET /items/ - получить список
  - GET /items/{id} - получить по ID
  - POST /items/ - создать
  - PUT /items/{id} - обновить
  - DELETE /items/{id} - удалить

### Docker конфигурация

#### `Dockerfile`
- Multi-stage build для production
- Оптимизированный размер образа
- Non-root пользователь
- Health check

#### `Dockerfile.dev`
- Образ для разработки
- Hot reload
- Development инструменты

#### `docker-compose.yml`
- Production конфигурация
- Готовые секции для PostgreSQL, Redis, Nginx
- Health checks
- Restart policies

#### `docker-compose.dev.yml`
- Development конфигурация
- Volume mounting для hot reload
- Debug режим

### Конфигурация инструментов

#### `pyproject.toml`
- **Black** - форматирование кода
- **isort** - сортировка импортов
- **mypy** - проверка типов

#### `.flake8`
- Проверка стиля кода
- Настройка правил линтера

#### `pytest.ini`
- Конфигурация тестов
- Покрытие кода
- Пути к тестам

### Документация

#### `README.md`
- Обзор проекта
- Инструкции по установке и запуску
- Примеры использования API
- Настройка и конфигурация

#### `QUICKSTART.md`
- Быстрый старт за 3-5 минут
- Минимальные инструкции для начала работы

#### `DEPLOY.md`
- Различные способы деплоя
- От VPS до Kubernetes
- Настройка Nginx и SSL
- CI/CD примеры

#### `CONTRIBUTING.md`
- Руководство для контрибьюторов
- Стиль кода
- Процесс разработки
- Pull Request процесс

## 🔄 Поток данных

```
HTTP Request
    ↓
NGINX (optional)
    ↓
FastAPI Application (main.py)
    ↓
CORS Middleware
    ↓
API Router (api/v1/api.py)
    ↓
Endpoint (api/v1/endpoints/*.py)
    ↓
Pydantic Validation
    ↓
Business Logic
    ↓
Response
```

## 🚀 Точки расширения

### 1. База данных
Добавьте в `app/`:
```
db/
├── __init__.py
├── base.py          # SQLAlchemy Base
├── session.py       # Database session
└── models/
    └── item.py      # SQLAlchemy models
```

### 2. Аутентификация
Добавьте в `app/`:
```
auth/
├── __init__.py
├── dependencies.py  # Auth dependencies
├── jwt.py          # JWT utilities
└── security.py     # Password hashing
```

### 3. Сервисы
Добавьте в `app/`:
```
services/
├── __init__.py
├── item_service.py
└── user_service.py
```

### 4. Middleware
Добавьте в `app/`:
```
middleware/
├── __init__.py
├── timing.py       # Request timing
└── logging.py      # Request logging
```

### 5. Schemas
Добавьте в `app/`:
```
schemas/
├── __init__.py
├── item.py         # Pydantic schemas
└── user.py
```

## 📊 Рекомендуемая архитектура для больших проектов

```
app/
├── api/
│   └── v1/
│       ├── endpoints/
│       └── dependencies/
├── core/
│   ├── config.py
│   ├── security.py
│   └── events.py
├── db/
│   ├── base.py
│   ├── session.py
│   └── models/
├── schemas/
│   ├── item.py
│   └── user.py
├── services/
│   ├── item_service.py
│   └── user_service.py
├── crud/
│   ├── base.py
│   ├── item.py
│   └── user.py
├── middleware/
│   └── timing.py
└── utils/
    └── helpers.py
```

## 🎯 Лучшие практики

1. **Разделение ответственности**: API endpoints → Services → CRUD → Models
2. **Dependency Injection**: Используйте FastAPI dependencies
3. **Pydantic Schemas**: Для валидации входных/выходных данных
4. **Type Hints**: Везде где возможно
5. **Тестирование**: Каждый endpoint должен иметь тесты
6. **Документация**: Используйте docstrings
7. **Конфигурация**: Через переменные окружения
8. **Логирование**: Структурированное логирование

---

**Структура готова к масштабированию и production использованию! 🚀**
