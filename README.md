# Трекер самолётов

Консольное приложение получает координаты страны через Nominatim и список самолётов в найденном прямоугольнике через OpenSky Network.

## Установка

```bash
poetry install
```

## Запуск

```bash
poetry run python main.py
```

## Тесты

```bash
poetry run pytest --cov=src
```
