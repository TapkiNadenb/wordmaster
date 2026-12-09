# Разработка

Документ для того, кто продолжит разработку WordMaster.

## Стек

Python 3.11, Flask 3.0.3, psycopg 3 (доступ к PostgreSQL 16), Alembic 1.14
(миграции), Bootstrap 5.3.3 (стили, файлы в lab7/static/). ORM нет:
запросы — SQL через psycopg, миграции — SQL через op.execute.

## Структура папок

```text
lab7/
  app.py               приложение Flask (маршруты, подключение к базе)
  requirements.txt     зависимости
  Dockerfile           сборка образа приложения
  alembic.ini          настройка Alembic
  migrations/          миграции: env.py и versions/001, 002
  templates/           шаблоны Jinja2 (base и страницы)
  static/              Bootstrap: css/bootstrap.min.css, js/bootstrap.bundle.min.js
docker-compose.yml     сервисы app, db, backup, restore
docs/                  документация
CHANGELOG.md           журнал версий
```

## Запуск для разработки

Нужен Docker (база поднимается compose) или локальная PostgreSQL:

```bash
docker compose up -d db
cd lab7
DATABASE_URL=postgres://app:app@localhost:5432/app python app.py
```

Перед запуском приложение ждёт базу и применяет миграции само.

## Сборка и публикация образа

```bash
cd lab7
docker buildx build --platform linux/amd64 -t tapkinadel/mispisit-lab1:0.0.7 --push .
```

## Правила разработки

- Структуру базы меняют только новой миграцией в `migrations/versions/`;
  применённые миграции не редактируют и не удаляют.
- Теги опубликованных образов (0.0.1–0.0.7) не перезаписывают: на них
  держится откат.
- Копии (`backup/`), пароли и токены в репозиторий не добавляют.
- Каждая работа — ветка `labN` и Pull Request в `main`; ветки после
  слияния не удаляют: по ним проверяют предыдущие версии.
- Версию продукта меняют в `app.py` (PROJECT_VERSION) и пишут строку
  в `CHANGELOG.md`.
- После изменения кода проходят сценарий `docs/testing.md`.

## Куда сообщать об ошибках

В раздел Issues репозитория:
https://github.com/TapkiNadenb/wordmaster/issues — описание шага,
что ожидалось, что получилось, версия (номер в шапке сайта).
