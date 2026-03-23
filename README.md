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

Базовый анализ (В корне проекта есть файл expample.log)

```bash
# Анализ файла логов
log-analyzer analyze /path/to/expample.log

# Сохранение результатов в JSON
log-analyzer analyze /path/to/expample.log -o results.json -f json

# Подробный вывод
log-analyzer analyze /path/to/expample.log -v
```

Режим реального времени

```bash
# Отслеживание изменений в логе
log-analyzer watch /path/to/access.log -i 5


Для проверки можно в соседнем терминале выполнить

```bash
echo '192.168.1.5 - - [10/Oct/2023:13:55:41 +0000] "GET /api/health HTTP/1.1" 200 512 "-" "curl/7.68.0" 0.045' >> example.log
```bash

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
