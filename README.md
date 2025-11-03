# 🧪 Rick & Morty API Scraper & Dashboard

<hr>

## Проєкт для асинхронного збору, зберігання та візуалізації даних персонажів із Rick & Morty API. Побудований на Django, Celery, Docker та PostgreSQL.

## 🚀 Особливості

- 🧠 Scraper: автоматичний імпорт персонажів із Rick & Morty API
- ⏱️ Celery + Beat: періодичні таски для синхронізації даних
- 🐳 Dockerized: ізольоване середовище для легкого деплою
- 🗃️ PostgreSQL: надійне зберігання даних з оптимізованими запитами
- 📊 Admin Dashboard: зручна панель для перегляду та управління персонажами
- 📄 Документація: чиста структура, HTML-гайди та README для швидкого старту

## 🧰 Стек технологій

- Django | Основний фреймворк
- Celery + Redis | Асинхронні таски та брокер
- PostgreSQL | Реляційна база даних
- Docker & Compose | Контейнеризація та оркестрація
- django-celery-beat | Планування періодичних задач

### How to run

- Copy .env.sample -> .enx and populate with all required data
- `docker-compose up --build`
- Create admin user & Create scheldule for running sync in DB
