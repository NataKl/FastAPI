# FastAPI Template

Шаблонное FastAPI приложение с Docker и настройками для деплоя.

## 🚀 Возможности

- ⚡ **FastAPI** - современный, быстрый веб-фреймворк
- 🐳 **Docker** - контейнеризация приложения
- 🔄 **Hot Reload** - автоматическая перезагрузка при разработке
- 📝 **Автоматическая документация** - Swagger UI и ReDoc
- 🔒 **CORS** настройка
- 🏗️ **Структурированный код** - модульная архитектура
- 🔐 **Готовность к безопасности** - JWT токены (шаблон)
- 🌐 **Nginx** конфигурация для прода
- 📦 **Multi-stage Docker build** для оптимизации

## 📁 Структура проекта

```
FastAPI/
│
├── app/
│   ├── __init__.py
│   ├── main.py              # Точка входа приложения
│   │
│   ├── api/
│   │   └── v1/
│   │       ├── __init__.py
│   │       ├── api.py       # Роутер API
│   │       └── endpoints/   # Эндпоинты API
│   │           ├── health.py
│   │           └── items.py
│   │
│   └── core/
│       ├── __init__.py
│       └── config.py        # Конфигурация приложения
│
├── scripts/                 # Скрипты для запуска
│   ├── start.sh
│   ├── start-dev.sh
│   ├── start.bat
│   └── start-dev.bat
│
├── .env.example             # Пример переменных окружения
├── .gitignore
├── .dockerignore
├── Dockerfile               # Production Dockerfile
├── Dockerfile.dev           # Development Dockerfile
├── docker-compose.yml       # Production compose
├── docker-compose.dev.yml   # Development compose
├── nginx.conf               # Nginx конфигурация
├── requirements.txt         # Python зависимости
├── Makefile                 # Команды для управления
└── README.md
```

## 🛠️ Установка и запуск

### Предварительные требования

- Python 3.11+
- Docker и Docker Compose (для запуска в контейнерах)

### Локальный запуск (без Docker)

1. **Клонируйте репозиторий**
```bash
git clone <your-repo-url>
cd FastAPI
```

2. **Создайте виртуальное окружение**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. **Установите зависимости**
```bash
pip install -r requirements.txt
```

4. **Создайте .env файл**
```bash
# Windows
copy .env.example .env

# Linux/Mac
cp .env.example .env
```

5. **Запустите приложение**

**Вариант 1: Напрямую**
```bash
uvicorn app.main:app --reload
```

**Вариант 2: С помощью Makefile**
```bash
make dev
```

**Вариант 3: С помощью скриптов**
```bash
# Windows
scripts\start-dev.bat

# Linux/Mac
chmod +x scripts/start-dev.sh
./scripts/start-dev.sh
```

Приложение будет доступно по адресу: http://localhost:8000

## 🐳 Запуск с Docker

### Development режим

```bash
# Запуск с hot reload
docker-compose -f docker-compose.dev.yml up

# Или через Makefile
make docker-dev
```

### Production режим

1. **Создайте .env файл**
```bash
cp .env.example .env
```

2. **Отредактируйте .env** и установите production значения:
```env
DEBUG=False
SECRET_KEY=your-super-secret-key-change-this
```

3. **Соберите и запустите**
```bash
# Сборка образа
docker-compose build

# Запуск
docker-compose up -d

# Или через Makefile
make docker-up
```

4. **Просмотр логов**
```bash
docker-compose logs -f

# Или
make docker-logs
```

5. **Остановка**
```bash
docker-compose down

# Или
make docker-down
```

## 📚 API Документация

После запуска приложения документация доступна по адресам:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/api/v1/openapi.json

## 🔍 Примеры API запросов

### Health Check
```bash
curl http://localhost:8000/api/v1/health
```

### Получить все элементы
```bash
curl http://localhost:8000/api/v1/items/
```

### Создать элемент
```bash
curl -X POST http://localhost:8000/api/v1/items/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Test Item",
    "description": "Test Description",
    "price": 99.99,
    "tax": 9.99
  }'
```

### Получить элемент по ID
```bash
curl http://localhost:8000/api/v1/items/1
```

### Обновить элемент
```bash
curl -X PUT http://localhost:8000/api/v1/items/1 \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Updated Item",
    "description": "Updated Description",
    "price": 149.99,
    "tax": 14.99
  }'
```

### Удалить элемент
```bash
curl -X DELETE http://localhost:8000/api/v1/items/1
```

## 🚢 Деплой

### Деплой на VPS/сервер

1. **Установите Docker и Docker Compose на сервере**

2. **Клонируйте репозиторий**
```bash
git clone <your-repo-url>
cd FastAPI
```

3. **Настройте переменные окружения**
```bash
cp .env.example .env
nano .env  # Отредактируйте под production
```

4. **Запустите с Docker Compose**
```bash
docker-compose up -d
```

5. **(Опционально) Настройте Nginx как reverse proxy**

Раскомментируйте секцию nginx в `docker-compose.yml` и настройте SSL сертификаты.

### Деплой с Nginx

1. **Раскомментируйте nginx сервис** в `docker-compose.yml`

2. **Настройте SSL сертификаты** (для HTTPS)
```bash
mkdir ssl
# Поместите cert.pem и key.pem в папку ssl
```

3. **Запустите с Nginx**
```bash
docker-compose up -d
```

Приложение будет доступно через Nginx на порту 80 (или 443 для HTTPS).

## 🔧 Makefile команды

```bash
make help          # Показать все доступные команды
make install       # Установить зависимости
make dev           # Запуск в dev режиме
make run           # Запуск в production режиме
make docker-build  # Собрать Docker образ
make docker-up     # Запустить с Docker Compose
make docker-down   # Остановить контейнеры
make docker-logs   # Просмотр логов
make docker-dev    # Запустить dev версию с Docker
make clean         # Очистить кэш и временные файлы
```

## 📦 Расширение функционала

### Добавление PostgreSQL

Раскомментируйте секцию `postgres` в `docker-compose.yml` и добавьте в `requirements.txt`:
```
asyncpg==0.29.0
sqlalchemy==2.0.25
```

### Добавление Redis

Раскомментируйте секцию `redis` в `docker-compose.yml` и добавьте в `requirements.txt`:
```
redis==5.0.1
```

### Добавление аутентификации

В шаблоне уже подключены библиотеки для JWT:
- `python-jose`
- `passlib`

Реализуйте эндпоинты для регистрации/логина в `app/api/v1/endpoints/`.

## 🔐 Безопасность

При деплое на production:

1. **Измените SECRET_KEY** в `.env`
2. **Установите DEBUG=False**
3. **Настройте правильные CORS origins**
4. **Используйте HTTPS** (настройте SSL в nginx)
5. **Ограничьте доступ к базе данных**
6. **Регулярно обновляйте зависимости**

## 📝 Переменные окружения

| Переменная | Описание | По умолчанию |
|-----------|----------|--------------|
| `APP_NAME` | Название приложения | FastAPI Template |
| `APP_VERSION` | Версия приложения | 1.0.0 |
| `DEBUG` | Режим отладки | False |
| `API_V1_PREFIX` | Префикс API v1 | /api/v1 |
| `HOST` | Хост для запуска | 0.0.0.0 |
| `PORT` | Порт для запуска | 8000 |
| `SECRET_KEY` | Секретный ключ | - |
| `BACKEND_CORS_ORIGINS` | CORS origins | [] |

## 🧪 Тестирование

Добавьте `pytest` и `httpx` в requirements.txt и создайте тесты в папке `tests/`.

```bash
pytest
```

## 📄 Лицензия

MIT

## 🤝 Вклад

Принимаются pull requests. Для крупных изменений сначала откройте issue.

## 📞 Поддержка

Если у вас есть вопросы, создайте issue в репозитории.

---

**Happy Coding! 🚀**
