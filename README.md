# WordMaster

Система для изучения технического английского языка по отраслям:
авиастроение, программирование, приборостроение.

Репозиторий лабораторных работ по дисциплине «Методы и средства проектирования
информационных систем и технологий». Каждая работа — в своей папке:

- `lab1/` — выбор технологической платформы и первая страница проекта (образ `tapkinadel/mispisit-lab1:0.0.1`)
- `lab2/` — три главные функции и страницы проекта (образ `tapkinadel/mispisit-lab1:0.0.2`)
- `lab3/` — постоянное хранение данных в PostgreSQL (образ `tapkinadel/mispisit-lab1:0.0.3`)

## Запуск

Репозиторий: https://github.com/TapkiNadenb/wordmaster
Ветка: lab3
Pull Request: https://github.com/TapkiNadenb/wordmaster/pull/2
Образ: tapkinadel/mispisit-lab1:0.0.3
Страница образа: https://hub.docker.com/r/tapkinadel/mispisit-lab1

```bash
git clone -b lab3 https://github.com/TapkiNadenb/wordmaster
cd wordmaster
docker compose up -d
```

После запуска приложение открывается по адресу: http://localhost:8080

Приложение (сервис `app`) и база данных PostgreSQL 16 (сервис `db`) поднимаются
одной командой `docker compose up -d`. Данные хранятся в именованном томе `dbdata`
и сохраняются между перезапусками: `docker compose down` и снова `docker compose up -d`
запись остаётся на месте.

Остановка: `docker compose down`
