# -*- coding: utf-8 -*-
"""Генерация отчёта по ЛР-4 (DOCX)."""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

BASE = r'D:\python\wordmaster-lab1\lab4'
PR_LINK = 'https://github.com/TapkiNadenb/wordmaster/pull/3'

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
p = center(doc.add_paragraph('Отчет по лабораторной работе №4'))
p.runs[0].font.bold = True
p = center(doc.add_paragraph('Тема: «Интерфейс и внешний вид рабочей версии»'))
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
     'приборостроение). В третьей работе три функции начали читать и записывать базу '
     'PostgreSQL, но страницы остались служебными. В этой работе выбран интерфейс '
     'версии 0.0.4 и собран его внешний вид: те же три функции можно пройти глазами '
     'по оформленным экранам. Платформа (Python 3.11, Flask 3.0.3) и база PostgreSQL '
     'остались без изменений.')

# ---------- 1. Выбор интерфейса ----------
h('1. Выбор интерфейса')
para('В WordMaster с данными работает обучающийся (пользователь): он ведёт личный '
     'словарь терминов. Клиент — тот же человек: система персональная, рабочие и '
     'клиентские экраны пока одни и те же. На третьем курсе система проектировалась '
     'как мобильное приложение; в эту версию телефон не входит, поэтому интерфейс '
     'этой версии — веб-кабинет тех же трёх функций. Мобильный клиентский интерфейс '
     'назван и отложен: при планировании и веба, и телефона общий стек — Flutter, '
     'решение зафиксировано в отчёте, но платформа первой работы ради него не менялась.')
para('Рассмотрены варианты: один интерфейс в том же приложении (страницы рисует '
     'бэкенд Flask); панель администратора в том же приложении; клиентский фронтенд '
     'отдельным сервисом (React/Vue). Выбран первый вариант — рабочие и клиентские '
     'экраны совпадают, отдельное UI-приложение без причины не требуется. Макеты '
     'третьего курса для мобильного приложения в эту версию не переносились: вместо '
     'них собран веб-макет тех же функций, потому что преподаватель проверяет '
     'веб-экран в браузере, а мобильная оболочка в контейнер не входит. Решение '
     'приведено в таблице 1.')

make_table(
    ['Кто работает с данными', 'Кто клиент', 'Где живёт интерфейс этой версии', 'Чем собран вид', 'Что в эту версию не вошло'],
    [('Обучающийся (пользователь)', 'Он же',
      'В том же приложении (Flask)', 'Bootstrap 5, серверные шаблоны Jinja2',
      'Мобильный клиент (Flutter) и отдельный клиентский сайт')],
    font_size=10)
caption('Таблица 1 — Решение об интерфейсе')
doc.add_paragraph()

para('Вид собран библиотекой оформления Bootstrap 5 (таблица 2). Файлы библиотеки '
     'лежат в папке lab4/static/ и попадают в образ: страница не зависит от '
     'доступности внешних сайтов. Способ сборки страниц — шаблоны Jinja2 выбранного '
     'во второй работе средства (Flask), новый способ сборки не брался.')

make_table(
    ['Библиотека', 'Версия', 'Зачем нужна'],
    [('Bootstrap (CSS)', '5.3.3', 'Единый стиль экранов: сетка, карточки, таблицы, формы, кнопки, навигация'),
     ('Bootstrap (JS bundle)', '5.3.3', 'Поведение компонентов навигации (сворачиваемое меню на малых экранах)')],
    font_size=11)
caption('Таблица 2 — Библиотека оформления')
doc.add_paragraph()

para('Интерфейс остаётся внутри контейнера приложения: второй сервис для '
     'пользовательского фронтенда не вводился. Экраны те же, что во второй работе '
     '(главная, список, форма, карточка, страница отказа) — пять экранов, новых '
     'экранов не добавлено. Всё поднимается одной командой вместе с базой.')

# ---------- 2. Экран ----------
h('2. Экран версии 0.0.4')
para('В шапке каждого экрана видны название продукта WordMaster и версия 0.0.4. '
     'Экраны собраны в одном стиле (рисунок 1) и с одной навигацией: с любой '
     'страницы можно попасть на главную и к остальным действиям без правки адреса. '
     'Пустой список выглядит законченным (рисунок 2), форма создаёт запись в базе '
     'третьей работы, и запись видна в списке (рисунок 3). Ошибочный сценарий '
     '(дубликат) по-прежнему виден на своей странице (рисунок 4).')

p = center(doc.add_paragraph())
p.add_run().add_picture(BASE + r'\screenshots\02-main.png', width=Cm(15))
caption('Рисунок 1 — Главная страница версии 0.0.4')

doc.add_paragraph()
p = center(doc.add_paragraph())
p.add_run().add_picture(BASE + r'\screenshots\01-empty-list.png', width=Cm(15))
caption('Рисунок 2 — Пустой список выглядит законченным')

doc.add_paragraph()
p = center(doc.add_paragraph())
p.add_run().add_picture(BASE + r'\screenshots\03-list-after-add.png', width=Cm(15))
caption('Рисунок 3 — Новая запись видна в списке и берётся из базы')

doc.add_paragraph()
p = center(doc.add_paragraph())
p.add_run().add_picture(BASE + r'\screenshots\04-rejected.png', width=Cm(15))
caption('Рисунок 4 — Отказ второй работы на своей странице')

# ---------- 3. Запуск ----------
h('3. Запуск одной командой')
para('В корне репозитория лежит docker-compose.yml. Строка name (mispisit-kostrigin) '
     'и том dbdata остались как в третьей работе. Сервис app — уже опубликованный '
     'образ tapkinadel/mispisit-lab1:0.0.4, строки build нет. Сервис db — тот же '
     'образ postgres:16, путь тома тот же, порт базы наружу не публикуется. '
     'Подключение к базе — по имени сервиса db, адрес из переменной окружения '
     'DATABASE_URL, ожидание готовности — через healthcheck и condition: '
     'service_healthy. Текст файла:')

compose = '''name: mispisit-kostrigin

services:
  app:
    image: tapkinadel/mispisit-lab1:0.0.4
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

para('Проверено: после docker compose up -d на чистом томе список пустой, запись с '
     'формы сохраняется, после docker compose down и повторного docker compose up -d '
     'без флага -v запись на месте, дубликат отклоняется со страницей отказа.')

# ---------- 4. Публикация ----------
h('4. Образ и команды запуска')
para('Образ приложения версии 0.0.4 собран под платформы linux/amd64 и linux/arm64 '
     'и опубликован в Docker Hub; прежние теги 0.0.1–0.0.3 не перезаписывались. '
     'Образ базы — официальный postgres:16. Блок, который преподаватель копирует '
     'для проверки:')
for line in ['Репозиторий: https://github.com/TapkiNadenb/wordmaster',
             'Ветка: lab4',
             'Pull Request: ' + PR_LINK,
             'Образ: tapkinadel/mispisit-lab1:0.0.4',
             '',
             'git clone -b lab4 https://github.com/TapkiNadenb/wordmaster',
             'cd wordmaster',
             'docker compose up -d']:
    p = para(line, indent=False, size=12)
    p.paragraph_format.first_line_indent = Cm(1.25)

# ---------- Заключение ----------
h('Заключение')
para('В ходе лабораторной работы для системы WordMaster выбран интерфейс версии '
     '0.0.4 — веб-кабинет внутри того же приложения: рабочий и клиентский экраны '
     'совпадают, мобильный клиент на Flutter назван и отложен. Внешний вид собран '
     'библиотекой Bootstrap 5 с локальными файлами в образе, шаблоны Jinja2 '
     'сохранены. Все экраны в одном стиле и с одной навигацией: три функции '
     'проходятся глазами, пустой список выглядит законченным, запись берётся из '
     'базы PostgreSQL, отказ виден на своей странице. Проект поднимается одной '
     'командой docker compose up -d вместе с базой, образ 0.0.4 опубликован под '
     'Intel и ARM, изменения оформлены веткой lab4 с Pull Request.')

doc.save(BASE + r'\МиСПИСИТ-ИСТбд-41-Всеволод-Костригин-Лаб-4.docx')
print('saved')
