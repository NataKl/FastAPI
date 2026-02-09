# 🚀 Быстрый старт

## Вариант 1: Локальный запуск (5 минут)

### Windows

```powershell
# 1. Создайте виртуальное окружение
python -m venv venv
venv\Scripts\activate

# 2. Установите зависимости
pip install -r requirements.txt

# 3. Создайте .env файл
copy .env.example .env

# 4. Запустите приложение
scripts\start-dev.bat
```

### Linux/Mac

```bash
# 1. Создайте виртуальное окружение
python -m venv venv
source venv/bin/activate

# 2. Установите зависимости
pip install -r requirements.txt

# 3. Создайте .env файл
cp .env.example .env

# 4. Запустите приложение
chmod +x scripts/start-dev.sh
./scripts/start-dev.sh
```

### Или используйте Makefile

```bash
make install  # Установить зависимости
make dev      # Запустить в dev режиме
```

## Вариант 2: Docker (3 минуты)

### Development режим с hot reload

```bash
# Windows PowerShell или Linux/Mac
docker-compose -f docker-compose.dev.yml up
```

### Production режим

```bash
# 1. Создайте .env файл
cp .env.example .env  # Linux/Mac
copy .env.example .env  # Windows

# 2. Запустите
docker-compose up -d

# 3. Просмотр логов
docker-compose logs -f
```

## 📍 Доступ к приложению

После запуска откройте в браузере:

- **Главная**: http://localhost:8000/api/v1/
- **Health Check**: http://localhost:8000/api/v1/health
- **API Docs (Swagger)**: http://localhost:8000/docs
- **API Docs (ReDoc)**: http://localhost:8000/redoc

## 🧪 Первые запросы

### Проверка работы

```bash
# Health check
curl http://localhost:8000/api/v1/health
```

### Создать item

```bash
curl -X POST http://localhost:8000/api/v1/items/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Test", "price": 99.99}'
```

### Получить все items

```bash
curl http://localhost:8000/api/v1/items/
```

## ⚙️ Настройка

Отредактируйте `.env` файл для изменения настроек:

```env
APP_NAME=My FastAPI App
DEBUG=True
PORT=8000
SECRET_KEY=your-secret-key
```

## 📖 Дальнейшие шаги

1. Изучите [README.md](README.md) для полной документации
2. Прочитайте [DEPLOY.md](DEPLOY.md) для инструкций по деплою
3. Откройте http://localhost:8000/docs для интерактивной API документации

## 🆘 Проблемы?

### Порт 8000 занят

Измените порт в `.env`:
```env
PORT=8001
```

### Docker контейнер не запускается

```bash
# Проверьте логи
docker-compose logs

# Пересоберите образ
docker-compose build --no-cache
docker-compose up -d
```

### Ошибка импорта

```bash
# Переустановите зависимости
pip install --upgrade -r requirements.txt
```

## ✅ Чеклист для начала работы

- [ ] Python 3.11+ установлен
- [ ] Зависимости установлены
- [ ] .env файл создан
- [ ] Приложение запущено
- [ ] http://localhost:8000/docs открывается
- [ ] Health check работает

---

**Готово! Теперь вы можете начать разработку! 🎉**
