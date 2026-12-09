# -*- coding: utf-8 -*-
"""Генерация отчёта по ЛР-3 (DOCX)."""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

BASE = r'D:\python\wordmaster-lab1\lab3'
PR_LINK = 'https://github.com/TapkiNadenb/wordmaster/pull/2'

doc = Document()
style = doc.styles['Normal']
style.font.name = 'Times New Roman'
style.font.size = Pt(14)
style.paragraph_format.first_line_indent = Cm(1.25)
style.paragraph_format.line_spacing = 1.15

def center(p):
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    return p

def h(text):
    p = doc.add_heading(text, level=1)
    p.paragraph_format.first_line_indent = Cm(0)
    for r in p.runs:
        r.font.color.rgb = RGBColor(0, 0, 0)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(14)
        r.font.bold = True
    return p

def para(text, indent=True, size=14):
    p = doc.add_paragraph(text)
    if not indent:
        p.paragraph_format.first_line_indent = Cm(0)
    for r in p.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(size)
    return p

def caption(text):
    p = center(doc.add_paragraph(text))
    for r in p.runs:
        r.font.size = Pt(12)
    return p

def make_table(headers, rows, font_size=11):
    t = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, htext in enumerate(headers):
        c = t.rows[0].cells[i]
        c.text = ''
        r = c.paragraphs[0].add_run(htext)
        r.font.bold = True
        r.font.size = Pt(font_size)
    for ri, row in enumerate(rows, start=1):
        for ci, val in enumerate(row):
            c = t.rows[ri].cells[ci]
            c.text = ''
            r = c.paragraphs[0].add_run(val)
            r.font.size = Pt(font_size)
    return t

# ---------- Титульный лист ----------
for t in ['МИНИСТЕРСТВО НАУКИ И ВЫСШЕГО ОБРАЗОВАНИЯ РОССИЙСКОЙ ФЕДЕРАЦИИ',
          'федеральное государственное бюджетное образовательное',
          'учреждение высшего образования',
          '«УЛЬЯНОВСКИЙ ГОСУДАРСТВЕННЫЙ ТЕХНИЧЕСКИЙ',
          'УНИВЕРСИТЕТ»']:
    p = center(doc.add_paragraph(t))
    for r in p.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12)

center(doc.add_paragraph())
for t in ['Факультет информационных систем и технологий',
          'Кафедра «Измерительно-вычислительные комплексы»']:
    p = center(doc.add_paragraph(t))
    for r in p.runs:
        r.font.size = Pt(12)

center(doc.add_paragraph())
center(doc.add_paragraph())
p = center(doc.add_paragraph('«Методы и средства проектирования информационных систем'))
center(doc.add_paragraph('и технологий»'))
p = center(doc.add_paragraph('Отчет по лабораторной работе №3'))
p.runs[0].font.bold = True
p = center(doc.add_paragraph('Тема: «Реализация постоянного хранения данных»'))
p.runs[0].font.bold = True
p = center(doc.add_paragraph('Информационная система: WordMaster'))
p.runs[0].font.bold = True

for _ in range(4):
    doc.add_paragraph()

for t in ['Выполнил: студент', 'гр. ИСТбд-41', 'Костригин В. Д.', 'Проверил:', 'Баженов Д. В.']:
    p = doc.add_paragraph(t)
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.left_indent = Cm(9)

doc.add_paragraph()
doc.add_paragraph()
p = center(doc.add_paragraph('Ульяновск, 2026 г.'))
for r in p.runs:
    r.font.size = Pt(12)

doc.add_page_break()

# ---------- Введение ----------
h('Введение')
para('Работа выполняется для информационной системы WordMaster — системы для изучения '
     'технического английского языка по отраслям (авиастроение, программирование, '
     'приборостроение). Во второй лабораторной работе три главные функции (добавление '
     'термина, просмотр словаря, отказ при дубликате) работали на временном хранении '
     'в JSON-файле: после остановки контейнера новые записи пропадали. В этой работе '
     'данные трёх функций перенесены в постоянное хранение — базу данных PostgreSQL, '
     'которая поднимается вторым сервисом рядом с приложением. Платформа (Python 3.11, '
     'Flask 3.0.3) и страницы не менялись.')

# ---------- 1. Решение о хранении ----------
h('1. Задача системы и выбор хранения')
para('WordMaster помогает специалистам и студентам запоминать профессиональную '
     'терминологию: пользователь добавляет термины с переводом в личный словарь, '
     'группирует их по отраслям и повторяет. Система обязана помнить словарь '
     'пользователя: термин, его перевод и отрасль. Термин относится к одной из '
     'трёх отраслей, то есть записи связаны: термин ссылается на отрасль. Поэтому '
     'выбрана реляционная база PostgreSQL 16 (образ postgres:16). Решение приведено '
     'в таблице 1.')

make_table(
    ['Задача системы', 'Что она должна помнить', 'Выбранное хранение', 'Почему этой задаче'],
    [('Изучение технического английского: личный словарь терминов',
      'термин с переводом и его отрасль (записи связаны)',
      'PostgreSQL',
      'термин ссылается на отрасль-справочник; реляционная связь и целостность обеспечиваются базой')],
    font_size=10)
caption('Таблица 1 — Выбор хранения под задачу системы')
doc.add_paragraph()

para('Поля, которые видны на страницах и принимаются формой, приведены в таблице 2. '
     'Схема третьего курса изменена: отрасль, бывшая атрибутом термина, выделена в '
     'отдельную таблицу-справочник industries — это контролирует допустимые значения '
     'и оформляет связь термин → отрасль. Сущности «пользователь» и «история '
     'повторений» из схемы третьего курса в эту работу не перенесены: регистрации '
     'пока нет, а история повторений относится к функциям следующих работ.')

make_table(
    ['Таблица', 'Поля, которые видны на страницах', 'Откуда взялась'],
    [('terms', 'термин, перевод, отрасль (ссылка)', 'Сущность «Термин» третьего курса, без лишних полей'),
     ('industries', 'название отрасли', 'Атрибут «отрасль» третьего курса, выделен в справочник')],
    font_size=10)
caption('Таблица 2 — Поля сущностей')
doc.add_paragraph()

para('Схема используемых сущностей (термин ссылается на отрасль):')
for line in ['Термин (terms)', '  |', '  *', 'Отрасль (industries)']:
    p = para(line, indent=False, size=12)
    p.paragraph_format.left_indent = Cm(1.25)

para('Доступ к базе из Flask обеспечивает драйвер psycopg 3 (пакет psycopg[binary]==3.2.3, '
     'записан в requirements.txt). ORM не используется: запросы небольшие, прямых '
     'SQL-команд через драйвер достаточно.')

# ---------- 2. Схема ----------
h('2. Создание пустой схемы')
para('Структура базы создаётся сама при запуске приложения: в методе init_schema() '
     'выполняются CREATE TABLE IF NOT EXISTS для таблиц industries и terms (terms '
     'ссылается на industries по внешнему ключу) и заполняется справочник трёх '
     'отраслей. Демо-записи терминов второй работы не переносятся: после запуска '
     'список терминов пустой (рисунок 1). Форма создаёт запись уже в базе, список '
     'и карточка читают из базы, ошибочный сценарий (дубликат) по-прежнему виден '
     'на своей странице (рисунок 3). На главной странице версия 0.0.3.')

doc.add_paragraph()
p = center(doc.add_paragraph())
p.add_run().add_picture(BASE + r'\screenshots\01-empty-list.png', width=Cm(15))
caption('Рисунок 1 — Пустой список терминов сразу после запуска')

# ---------- 3. Compose ----------
h('3. Совместный запуск приложения и базы')
para('В корне репозитория лежит docker-compose.yml с двумя сервисами: app — уже '
     'опубликованный образ tapkinadel/mispisit-lab1:0.0.3 (строки build нет, на '
     'компьютере преподавателя проект не собирается), db — официальный образ postgres:16 '
     'с фиксированным тегом. У базы именованный том dbdata с файлами СУБД. Приложение '
     'подключается к базе по имени сервиса db, адрес задаётся переменной окружения '
     'DATABASE_URL из файла compose, в коде пароля строкой нет. Порт наружу открыт '
     'только у приложения. Ожидание готовности базы сделано через healthcheck '
     '(pg_isready) у сервиса db и condition: service_healthy у приложения; кроме того, '
     'приложение при старте повторяет попытку подключения. Текст docker-compose.yml:')

compose = '''name: mispisit-kostrigin

services:
  app:
    image: tapkinadel/mispisit-lab1:0.0.3
    ports:
      - "8080:8080"
    environment:
      DATABASE_URL: postgres://app:app@db:5432/app
    depends_on:
      db:
        condition: service_healthy

  db:
    image: postgres:16
    environment:
      POSTGRES_USER: app
      POSTGRES_PASSWORD: app
      POSTGRES_DB: app
    volumes:
      - dbdata:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U app -d app"]
      interval: 5s
      timeout: 3s
      retries: 10

volumes:
  dbdata:'''
for line in compose.split('\n'):
    p = para(line, indent=False, size=10)
    p.paragraph_format.first_line_indent = Cm(1.25)
    p.paragraph_format.line_spacing = 1.0

# ---------- 4. Проверка сохранности ----------
h('4. Проверка сохранности данных')
para('После docker compose up -d список терминов пустой. Через форму добавлен термин '
     '«thrust reverser» — он появился в списке (рисунок 2). Затем выполнены команды '
     'docker compose down и снова docker compose up -d (без флага -v): контейнеры '
     'удалены и созданы заново, а запись осталась на месте, потому что файлы базы '
     'лежат в именованном томе dbdata. Запись пережила перезапуск (рисунок 2 '
     'соответствует списку и после повторного запуска).')

doc.add_paragraph()
p = center(doc.add_paragraph())
p.add_run().add_picture(BASE + r'\screenshots\02-list-after-add.png', width=Cm(15))
caption('Рисунок 2 — Список после новой записи; та же запись сохраняется после '
        'docker compose down и docker compose up -d')

doc.add_paragraph()
p = center(doc.add_paragraph())
p.add_run().add_picture(BASE + r'\screenshots\03-rejected.png', width=Cm(15))
caption('Рисунок 3 — Отказ второй работы (дубликат) по-прежнему виден на своей странице')

# ---------- 5. Публикация ----------
h('5. Образ и команды запуска')
para('Образ приложения версии 0.0.3 собран сразу под две платформы (linux/amd64 и '
     'linux/arm64) и опубликован в Docker Hub. Теги 0.0.1 и 0.0.2 не перезаписывались. '
     'Образ базы — официальный postgres:16, его скачивает Docker Compose. Блок, '
     'который преподаватель копирует для проверки:')
for line in ['Репозиторий: https://github.com/TapkiNadenb/wordmaster',
             'Ветка: lab3',
             'Pull Request: ' + PR_LINK,
             'Образ: tapkinadel/mispisit-lab1:0.0.3',
             'Страница образа: https://hub.docker.com/r/tapkinadel/mispisit-lab1',
             '',
             'git clone -b lab3 https://github.com/TapkiNadenb/wordmaster',
             'cd wordmaster',
             'docker compose up -d']:
    p = para(line, indent=False, size=12)
    p.paragraph_format.first_line_indent = Cm(1.25)

# ---------- Заключение ----------
h('Заключение')
para('В ходе лабораторной работы под задачу системы WordMaster выбрано постоянное '
     'хранение — PostgreSQL 16: словарь терминов состоит из связанных записей (термин '
     'ссылается на отрасль-справочник). Данные трёх функций перенесены из JSON-файла '
     'в базу: структура создаётся приложением при запуске, список после запуска пустой, '
     'запись с формы сохраняется в базе. Приложение и база поднимаются вместе одной '
     'командой docker compose up -d; после docker compose down и повторного '
     'docker compose up -d без флага -v запись остаётся на месте благодаря именованному '
     'тому dbdata. Образ приложения 0.0.3 опубликован под платформы Intel и ARM, '
     'изменения оформлены веткой lab3 с Pull Request.')

doc.save(BASE + r'\МиСПИСИТ-ИСТбд-41-Всеволод-Костригин-Лаб-3.docx')
print('saved')
