# Руководство по деплою FastAPI приложения

## 🚀 Быстрый старт для деплоя

### 1. Деплой на Ubuntu/Debian сервер

#### Подготовка сервера

```bash
# Обновите систему
sudo apt update && sudo apt upgrade -y

# Установите Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Установите Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Добавьте пользователя в группу docker
sudo usermod -aG docker $USER
newgrp docker
```

#### Деплой приложения

```bash
# Клонируйте репозиторий
git clone <your-repo-url>
cd FastAPI

# Создайте и настройте .env
cp .env.example .env
nano .env

# Запустите приложение
docker-compose up -d

# Проверьте статус
docker-compose ps
docker-compose logs -f
```

### 2. Деплой с Nginx (рекомендуется для production)

#### Установка Nginx на хост-машине

```bash
sudo apt install nginx -y
```

#### Настройка Nginx

Создайте файл `/etc/nginx/sites-available/fastapi`:

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Активируйте конфигурацию:

```bash
sudo ln -s /etc/nginx/sites-available/fastapi /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

#### Настройка SSL с Let's Encrypt

```bash
# Установите certbot
sudo apt install certbot python3-certbot-nginx -y

# Получите сертификат
sudo certbot --nginx -d your-domain.com

# Автообновление сертификатов
sudo certbot renew --dry-run
```

### 3. Деплой через systemd (без Docker)

#### Создайте systemd service

Файл `/etc/systemd/system/fastapi.service`:

```ini
[Unit]
Description=FastAPI Application
After=network.target

[Service]
Type=simple
User=your-user
WorkingDirectory=/path/to/FastAPI
Environment="PATH=/path/to/FastAPI/venv/bin"
ExecStart=/path/to/FastAPI/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

#### Запустите сервис

```bash
sudo systemctl daemon-reload
sudo systemctl enable fastapi
sudo systemctl start fastapi
sudo systemctl status fastapi
```

### 4. Деплой на Heroku

```bash
# Установите Heroku CLI
curl https://cli-assets.heroku.com/install.sh | sh

# Войдите в Heroku
heroku login

# Создайте приложение
heroku create your-app-name

# Добавьте Procfile
echo "web: uvicorn app.main:app --host 0.0.0.0 --port \$PORT" > Procfile

# Задеплойте
git push heroku main

# Откройте приложение
heroku open
```

### 5. Деплой на Railway

1. Зарегистрируйтесь на [Railway.app](https://railway.app)
2. Подключите GitHub репозиторий
3. Railway автоматически определит Dockerfile
4. Настройте переменные окружения в панели управления
5. Деплой произойдет автоматически

### 6. Деплой на DigitalOcean App Platform

1. Создайте аккаунт на [DigitalOcean](https://www.digitalocean.com)
2. Выберите "App Platform"
3. Подключите GitHub репозиторий
4. Выберите Dockerfile
5. Настройте переменные окружения
6. Запустите деплой

### 7. Деплой с Docker Swarm

```bash
# Инициализируйте swarm
docker swarm init

# Деплой stack
docker stack deploy -c docker-compose.yml fastapi-stack

# Проверьте сервисы
docker service ls
docker service logs fastapi-stack_fastapi
```

### 8. Деплой в Kubernetes

Создайте файл `k8s-deployment.yaml`:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: fastapi-deployment
spec:
  replicas: 3
  selector:
    matchLabels:
      app: fastapi
  template:
    metadata:
      labels:
        app: fastapi
    spec:
      containers:
      - name: fastapi
        image: your-registry/fastapi-app:latest
        ports:
        - containerPort: 8000
        env:
        - name: DEBUG
          value: "False"
---
apiVersion: v1
kind: Service
metadata:
  name: fastapi-service
spec:
  type: LoadBalancer
  ports:
  - port: 80
    targetPort: 8000
  selector:
    app: fastapi
```

Примените конфигурацию:

```bash
kubectl apply -f k8s-deployment.yaml
kubectl get services
```

## 🔒 Чеклист безопасности для production

- [ ] Изменен `SECRET_KEY` на случайный сложный ключ
- [ ] `DEBUG=False` в production
- [ ] Настроены правильные CORS origins
- [ ] Используется HTTPS (SSL сертификаты установлены)
- [ ] Firewall настроен (открыты только необходимые порты)
- [ ] Регулярное резервное копирование данных
- [ ] Monitoring и логирование настроены
- [ ] Rate limiting настроен
- [ ] Регулярное обновление зависимостей
- [ ] Использование secrets management (не храните секреты в git)

## 📊 Мониторинг

### С помощью Docker stats

```bash
docker stats
```

### Prometheus + Grafana

Добавьте в `requirements.txt`:
```
prometheus-fastapi-instrumentator==6.1.0
```

Добавьте в `app/main.py`:
```python
from prometheus_fastapi_instrumentator import Instrumentator

app = create_application()
Instrumentator().instrument(app).expose(app)
```

### Логирование

Используйте структурированное логирование с помощью `structlog` или `python-json-logger`.

## 🔄 CI/CD

### GitHub Actions

Создайте `.github/workflows/deploy.yml`:

```yaml
name: Deploy

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Build and push Docker image
        run: |
          docker build -t your-registry/fastapi-app:latest .
          docker push your-registry/fastapi-app:latest
      
      - name: Deploy to server
        uses: appleboy/ssh-action@master
        with:
          host: ${{ secrets.SERVER_HOST }}
          username: ${{ secrets.SERVER_USER }}
          key: ${{ secrets.SSH_KEY }}
          script: |
            cd /path/to/app
            docker-compose pull
            docker-compose up -d
```

## 🔧 Troubleshooting

### Проверка логов

```bash
# Docker logs
docker-compose logs -f

# Systemd logs
sudo journalctl -u fastapi -f

# Nginx logs
sudo tail -f /var/log/nginx/error.log
sudo tail -f /var/log/nginx/access.log
```

### Проверка портов

```bash
# Проверить, что порт открыт
sudo netstat -tulpn | grep 8000

# Проверить соединение
curl http://localhost:8000/api/v1/health
```

### Перезапуск сервисов

```bash
# Docker
docker-compose restart

# Systemd
sudo systemctl restart fastapi

# Nginx
sudo systemctl restart nginx
```

## 📈 Масштабирование

### Горизонтальное масштабирование с Docker Compose

```yaml
services:
  fastapi:
    deploy:
      replicas: 3
```

### Load Balancing с Nginx

Настройте upstream в nginx.conf:

```nginx
upstream fastapi_backend {
    server fastapi-1:8000;
    server fastapi-2:8000;
    server fastapi-3:8000;
}
```

---

**Успешного деплоя! 🚀**
