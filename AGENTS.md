# AGENTS.md

Стек: Python 3.11, Flask 3.0.3, psycopg 3, PostgreSQL 16, Alembic 1.14,
Bootstrap 5.3.3 (локальные файлы). ORM нет, запросы — SQL.

Запуск: `docker compose up -d` в корне репозитория, сайт http://localhost:8080.
Проверка: сценарий docs/testing.md. Структура: lab7/ — код, миграции и
шаблоны текущей версии, docker-compose.yml — сервисы, docs/ — документация.

Правила:
- структуру базы меняют только новой миграцией в lab7/migrations/versions/,
  применённые миграции не правят и не удаляют;
- теги опубликованных образов (0.0.1–0.0.7) не перезаписывают;
- папку backup, пароли и токены в репозиторий не добавляют;
- версию меняют в lab7/app.py (PROJECT_VERSION) и пишут строку в CHANGELOG.md;
- после изменения кода проходят сценарий docs/testing.md;
- изменения оформляют веткой и Pull Request, как описано в CONTRIBUTING.md.
