# Руководство по участию в разработке

Спасибо за интерес к проекту! Мы приветствуем вклад от сообщества.

## 🚀 Начало работы

### Настройка окружения разработки

1. **Форкните репозиторий** на GitHub

2. **Клонируйте ваш форк**
```bash
git clone https://github.com/your-username/FastAPI.git
cd FastAPI
```

3. **Создайте виртуальное окружение**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

4. **Установите зависимости для разработки**
```bash
pip install -r requirements-dev.txt
```

5. **Создайте .env файл**
```bash
cp .env.example .env
```

6. **Запустите приложение**
```bash
make dev
# или
uvicorn app.main:app --reload
```

## 📝 Процесс разработки

### Создание ветки

Создайте новую ветку для вашей функции или исправления:

```bash
git checkout -b feature/your-feature-name
# или
git checkout -b fix/bug-description
```

Используйте префиксы:
- `feature/` - для новых функций
- `fix/` - для исправления багов
- `docs/` - для изменений в документации
- `refactor/` - для рефакторинга кода
- `test/` - для добавления тестов

### Разработка

1. **Пишите код** согласно стилю проекта
2. **Добавляйте тесты** для новой функциональности
3. **Обновляйте документацию** если необходимо

### Проверка кода

Перед коммитом запустите проверки:

```bash
# Форматирование кода
black app tests
isort app tests

# Проверка стиля
flake8 app tests

# Проверка типов
mypy app

# Запуск тестов
pytest

# Или все вместе через Makefile
make test
```

### Коммит изменений

Следуйте [Conventional Commits](https://www.conventionalcommits.org/):

```bash
git add .
git commit -m "feat: add new feature"
# или
git commit -m "fix: resolve issue with..."
# или
git commit -m "docs: update README"
```

Типы коммитов:
- `feat:` - новая функция
- `fix:` - исправление бага
- `docs:` - изменения в документации
- `style:` - форматирование, пропущенные точки с запятой и т.д.
- `refactor:` - рефакторинг кода
- `test:` - добавление или изменение тестов
- `chore:` - обновление зависимостей, настройки и т.д.

## 🧪 Тестирование

### Запуск тестов

```bash
# Все тесты
pytest

# С покрытием
pytest --cov=app --cov-report=html

# Конкретный файл
pytest tests/test_main.py

# Конкретный тест
pytest tests/test_main.py::test_health_check
```

### Написание тестов

- Тесты должны быть в папке `tests/`
- Имя файла должно начинаться с `test_`
- Имя функции теста должно начинаться с `test_`
- Используйте фикстуры для переиспользования кода
- Стремитесь к 80%+ покрытию кода

Пример теста:

```python
def test_example():
    """Test description."""
    # Arrange
    expected = "value"
    
    # Act
    result = some_function()
    
    # Assert
    assert result == expected
```

## 📋 Pull Request процесс

1. **Убедитесь** что все тесты проходят
2. **Обновите** документацию если необходимо
3. **Создайте Pull Request** на GitHub
4. **Опишите** ваши изменения подробно
5. **Свяжите** с issue если применимо
6. **Дождитесь** review

### Шаблон Pull Request

```markdown
## Описание
Краткое описание изменений

## Тип изменения
- [ ] Исправление бага
- [ ] Новая функция
- [ ] Критическое изменение
- [ ] Документация

## Как было протестировано
Опишите как вы тестировали изменения

## Чеклист
- [ ] Код следует стилю проекта
- [ ] Я провел самопроверку кода
- [ ] Код прокомментирован в сложных местах
- [ ] Документация обновлена
- [ ] Нет новых предупреждений
- [ ] Добавлены тесты
- [ ] Все тесты проходят
```

## 🎨 Стиль кода

### Python

- Следуйте [PEP 8](https://pep8.org/)
- Используйте type hints
- Максимальная длина строки: 120 символов
- Используйте `black` для форматирования
- Используйте `isort` для сортировки импортов

### Пример хорошего кода

```python
from typing import Optional

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()


class Item(BaseModel):
    """Item model."""
    
    name: str
    description: Optional[str] = None
    price: float


@router.post("/items/", response_model=Item)
async def create_item(item: Item) -> Item:
    """
    Create a new item.
    
    Args:
        item: Item data
        
    Returns:
        Created item
        
    Raises:
        HTTPException: If item creation fails
    """
    # Бизнес-логика здесь
    return item
```

## 📚 Документация

- Используйте docstrings для функций и классов
- Обновляйте README.md при добавлении новых функций
- Комментируйте сложную логику
- Используйте type hints

## 🐛 Сообщение о багах

При создании issue о баге включите:

- Описание бага
- Шаги для воспроизведения
- Ожидаемое поведение
- Фактическое поведение
- Окружение (OS, Python версия и т.д.)
- Скриншоты если применимо

## 💡 Предложение функций

При создании issue с предложением включите:

- Описание функции
- Зачем она нужна
- Примеры использования
- Альтернативы которые вы рассматривали

## 📞 Связь

- GitHub Issues - для багов и предложений
- GitHub Discussions - для вопросов и обсуждений

## 📜 Лицензия

Внося вклад, вы соглашаетесь что ваш код будет лицензирован под MIT License.

---

Спасибо за вклад в проект! 🎉
