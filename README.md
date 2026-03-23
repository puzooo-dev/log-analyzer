# Log Analyzer

Анализатор логов веб-сервиса для статистического анализа запросов.

## Возможности

- Парсинг логов в формате nginx (combined)
- Расчет статистики: среднее, медиана, перцентили времени ответа
- Анализ статус кодов и HTTP методов
- Определение популярных путей
- Экспорт результатов в JSON и текстовый формат
- Режим реального времени для отслеживания изменений
- Валидация формата логов

## Установка

### Локальная установка

```bash
# Клонирование репозитория
git clone https://github.com/yourusername/log-analyzer.git
cd log-analyzer

# Создание виртуального окружения
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate  # Windows

# Установка зависимостей
pip install -r requirements.txt
pip install -e .
```

Установка для разработки

```bash
pip install -r requirements-dev.txt
pre-commit install

Docker

```bash
# Сборка образа
make docker-build

# Запуск
make docker-run
```

Использование

Базовый анализ

```bash
# Анализ файла логов
log-analyzer analyze /path/to/access.log

# Сохранение результатов в JSON
log-analyzer analyze /path/to/access.log -o results.json -f json

# Подробный вывод
log-analyzer analyze /path/to/access.log -v
```

Режим реального времени

```bash
# Отслеживание изменений в логе
log-analyzer watch /path/to/access.log -i 5
```

Валидация

```bash
# Проверка формата логов
log-analyzer validate /path/to/access.log
```

Справка

```bash
log-analyzer --help
log-analyzer analyze --help
```

Пример вывода

```
============================================================
СТАТИСТИКА ЗАПРОСОВ
============================================================
Всего запросов: 15000
Уникальных IP: 2345
Диапазон времени: 2023-10-10 10:00:00 - 2023-10-10 18:00:00

ВРЕМЯ ОТВЕТА:
  Среднее: 0.245 с
  Медиана: 0.123 с
  95-й перцентиль: 0.890 с
  99-й перцентиль: 1.234 с
  Минимальное: 0.001 с
  Максимальное: 5.678 с

...
```

Разработка

Запуск тестов

```bash
# Все тесты
make test

# С покрытием
pytest tests/ -v --cov=src --cov-report=html
```

Линтинг и форматирование

```bash
# Линтинг
make lint

# Форматирование
make format
```

Pre-commit хуки

```bash
pre-commit install
pre-commit run --all-files
```

Структура проекта

```
log-analyzer/
├── src/           # Исходный код
│   ├── parser.py  # Парсер логов
│   ├── analyzer.py # Анализатор
│   ├── models.py  # Модели данных
│   ├── utils.py   # Утилиты
│   └── cli.py     # CLI интерфейс
├── tests/         # Тесты
├── .github/       # CI/CD конфигурация
└── Dockerfile     # Docker конфигурация
```

Требования

· Python 3.9+
· Зависимости в requirements.txt

Лицензия

MIT

```

### `.gitignore`
```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
env.bak/
venv.bak/
pythonenv*

# IDE
.vscode/
.idea/
*.swp
*.swo

# Testing
.coverage
htmlcov/
.pytest_cache/
.tox/

# Distribution
dist/
build/
*.egg-info/

# Logs
*.log
logs/

# Docker
.dockerignore

# OS
.DS_Store
Thumbs.db

# Project specific
output/
*.json
!example.json
```

Запуск и проверка

После создания всех файлов, выполните следующие команды для проверки:

```bash
# Установка зависимостей для разработки
make install-dev

# Проверка линтерами
make lint

# Форматирование кода
make format

# Запуск тестов
make test

# Сборка Docker образа
make docker-build

# Пример использования
log-analyzer analyze examples/access.log
```

Этот проект включает все современные практики разработки:

· ✅ Чистая архитектура с разделением ответственности
· ✅ Type hints и статическая типизация (mypy)
· ✅ Модульное тестирование с pytest
· ✅ Линтеры (flake8, black, isort)
· ✅ Pre-commit хуки
· ✅ Docker контейнеризация
· ✅ CI/CD через GitHub Actions
· ✅ Документация в README
· ✅ Makefile для автоматизации
· ✅ Обработка ошибок
· ✅ Логирование прогресса