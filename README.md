# FastAPI Starter Kit

Готовый шаблон проекта на FastAPI с использованием Docker, PostgreSQL и SQLAlchemy. Подходит для быстрого создания REST API с чистой архитектурой.

---

## Стек технологий

* Python 3.11
* FastAPI
* SQLAlchemy
* PostgreSQL 15
* Docker + Docker Compose
* Pydantic
* Uvicorn ASGI Server

---

## Быстрый старт

### 1. Клонировать репозиторий
```
git clone https://github.com/EvdokDima/FastApi-starter.git
cd FastApi-starter
```

### 2. Настроить переменные окружения в .env

```
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_DB=app_db
DATABASE_URL=postgresql+psycopg2://postgres:postgres@db:5432/app_db
```

### 3. Собрать и запустить проект
```
docker-compose up --build
```

### 4. Проверить работоспособность API

Открыть в браузере или Postman:

GET http://localhost:8080/ping

Ответ:

```
{"ping": "pong!"}
```
---


## Разработка

* Добавление новых эндпоинтов осуществляется в api/v1/endpoints/.
* Модели данных описываются в db/models/.
* Операции с БД реализуются в db/crud/.
* Все настройки безопасности (хэширование, JWT) находятся в core/security.py.

---

## Планы на расширение

* JWT-авторизация
* Alembic миграции (по необходимости)
* Redis-кэширование
* Асинхронные задачи (Celery)
* CORS-настройки
* Pre-commit хуки (Black, isort, flake8)

---