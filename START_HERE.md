# 👋 НАЧНИТЕ ОТСЮДА!

## Добро пожаловать в FastAPI Template!

Это полнофункциональное шаблонное приложение FastAPI, готовое к разработке и деплою.

---

## 🎯 Что дальше? (выберите свой путь)

### 🚀 Я хочу быстро запустить приложение

➡️ Откройте **[QUICKSTART.md](QUICKSTART.md)**

Это займет 3-5 минут!

---

### 🪟 Я использую Windows

➡️ Откройте **[WINDOWS_SETUP.md](WINDOWS_SETUP.md)**

Подробная инструкция специально для Windows с решением типичных проблем.

---

### 📚 Я хочу изучить проект подробно

➡️ Откройте **[README.md](README.md)**

Полная документация со всеми деталями.

---

### 🚢 Я хочу задеплоить приложение

➡️ Откройте **[DEPLOY.md](DEPLOY.md)**

Инструкции для деплоя на VPS, Heroku, Railway, Kubernetes и др.

---

### 👨‍💻 Я хочу начать разработку

➡️ Откройте **[CONTRIBUTING.md](CONTRIBUTING.md)**

Руководство по разработке, тестированию и стилю кода.

---

### 🗂️ Я хочу понять структуру проекта

➡️ Откройте **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)**

Подробное описание структуры и архитектуры.

---

## ⚡ Самый быстрый старт (одна команда!)

### С Docker:
```bash
docker-compose up
```

### Без Docker:
```bash
# Windows
python -m venv venv && venv\Scripts\activate && pip install -r requirements.txt && copy .env.example .env && uvicorn app.main:app --reload

# Linux/Mac
python -m venv venv && source venv/bin/activate && pip install -r requirements.txt && cp .env.example .env && uvicorn app.main:app --reload
```

Затем откройте: **http://localhost:8000/docs**

---

## 📋 Быстрая справка

### Что включено?

✅ FastAPI приложение с примерами API  
✅ Docker конфигурация (production + dev)  
✅ Автоматическая документация API  
✅ Тесты с pytest  
✅ Линтеры и форматтеры (black, flake8, mypy)  
✅ CI/CD примеры  
✅ Подробная документация  
✅ Скрипты для Windows и Linux  

### Основные команды

```bash
# Установка
pip install -r requirements.txt

# Запуск (dev)
uvicorn app.main:app --reload

# Запуск (docker)
docker-compose up

# Тесты
pytest

# Форматирование
black app tests
```

### Основные endpoints

- `GET /api/v1/` - Root endpoint
- `GET /api/v1/health` - Health check
- `GET /api/v1/items/` - Список items
- `POST /api/v1/items/` - Создать item
- `GET /api/v1/items/{id}` - Получить item
- `PUT /api/v1/items/{id}` - Обновить item
- `DELETE /api/v1/items/{id}` - Удалить item

### Документация API

После запуска:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

## 📁 Файлы документации

| Файл | Описание |
|------|----------|
| **README.md** | Полная документация проекта |
| **QUICKSTART.md** | Быстрый старт за 3-5 минут |
| **WINDOWS_SETUP.md** | Подробная инструкция для Windows |
| **DEPLOY.md** | Инструкции по деплою |
| **CONTRIBUTING.md** | Руководство для разработчиков |
| **PROJECT_STRUCTURE.md** | Структура проекта |
| **CHANGELOG.md** | История изменений |
| **INFO.txt** | Краткая информация о проекте |

---

## 🆘 Нужна помощь?

1. **Проблемы с установкой?** → [WINDOWS_SETUP.md](WINDOWS_SETUP.md) (раздел "Решение проблем")
2. **Вопросы по API?** → Откройте http://localhost:8000/docs
3. **Хотите добавить функции?** → [CONTRIBUTING.md](CONTRIBUTING.md)
4. **Проблемы с Docker?** → [DEPLOY.md](DEPLOY.md)

---

## 🎯 Рекомендуемый порядок действий

1. ✅ **Прочитайте этот файл** (вы здесь!)
2. 📖 **Откройте QUICKSTART.md** и запустите приложение
3. 🌐 **Откройте http://localhost:8000/docs** и изучите API
4. 💻 **Начните разработку** - модифицируйте `app/api/v1/endpoints/`
5. 🧪 **Запустите тесты** - `pytest`
6. 🚢 **Деплой** - когда будете готовы, см. DEPLOY.md

---

## 🌟 Что можно сделать дальше?

- [ ] Добавить базу данных (PostgreSQL)
- [ ] Добавить аутентификацию (JWT)
- [ ] Добавить кэширование (Redis)
- [ ] Добавить WebSocket endpoints
- [ ] Добавить фоновые задачи (Celery)
- [ ] Настроить CI/CD
- [ ] Добавить мониторинг (Prometheus)

Примеры и инструкции есть в документации!

---

## 💡 Совет

**Откройте два окна терминала:**

1. В первом запустите приложение:
   ```bash
   uvicorn app.main:app --reload
   ```

2. Во втором работайте с кодом, запускайте тесты и т.д.

При изменении кода приложение автоматически перезапустится!

---

## ✨ Готовы начать?

### Следующий шаг → Откройте [QUICKSTART.md](QUICKSTART.md)

---

<div align="center">

**Создано с ❤️ для быстрого старта разработки на FastAPI**

*Happy Coding! 🚀*

</div>
