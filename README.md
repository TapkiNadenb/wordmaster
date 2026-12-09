# WordMaster

Система для изучения технического английского языка по отраслям:
авиастроение, программирование, приборостроение.

Репозиторий лабораторных работ по дисциплине «Методы и средства проектирования
информационных систем и технологий». Каждая работа — в своей папке:

- `lab1/` — выбор технологической платформы и первая страница проекта (образ `tapkinadel/mispisit-lab1:0.0.1`)
- `lab2/` — три главные функции и страницы проекта (образ `tapkinadel/mispisit-lab1:0.0.2`)
- `lab3/` — постоянное хранение данных в PostgreSQL (образ `tapkinadel/mispisit-lab1:0.0.3`)
- `lab4/` — интерфейс и внешний вид рабочей версии, Bootstrap 5 (образ `tapkinadel/mispisit-lab1:0.0.4`)
- `lab5/` — уведомление о добавлении термина (образ `tapkinadel/mispisit-lab1:0.0.5`)

## Запуск

Репозиторий: https://github.com/TapkiNadenb/wordmaster
Ветка: lab5
Pull Request: https://github.com/TapkiNadenb/wordmaster/pull/4
Образ: tapkinadel/mispisit-lab1:0.0.5

```bash
git clone -b lab5 https://github.com/TapkiNadenb/wordmaster
cd wordmaster
docker compose up -d
```

После запуска приложение открывается по адресу: http://localhost:8080

Приложение (сервис `app`, образ 0.0.5) и база данных PostgreSQL 16 (сервис `db`)
поднимаются одной командой `docker compose up -d`. Данные хранятся в именованном
томе `dbdata` и сохраняются между перезапусками.

Остановка: `docker compose down`
