# -*- coding: utf-8 -*-
"""Генерация отчёта по ЛР-2 (DOCX)."""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

BASE = r'D:\python\wordmaster-lab1\lab2'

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
p = center(doc.add_paragraph('Отчет по лабораторной работе №2'))
p.runs[0].font.bold = True
p = center(doc.add_paragraph('Тема: «Три главные функции и страницы проекта»'))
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

# ---------- Вступление ----------
h('Введение')
para('Работа выполняется для информационной системы WordMaster — системы для изучения '
     'технического английского языка по отраслям (авиастроение, программирование, '
     'приборостроение), спроектированной на третьем курсе. В первой лабораторной работе '
     'была выбрана технологическая платформа (Python 3.11, фреймворк Flask 3.0.3) и '
     'упакована первая страница проекта в Docker-образ. В этой работе тем же средством '
     'собирается каркас приложения: выбраны три главные функции системы, для каждой '
     'сделана страница, страницы связаны навигацией. Платформа не менялась, второй '
     'контейнер не создавался.')

# ---------- 1. Три функции ----------
h('1. Три главные функции проекта')
para('Из функциональных требований проекта (FR-03, FR-05, FR-08, FR-13) выбраны три '
     'основных действия, без которых систему нельзя назвать WordMaster: добавление '
     'термина в личный словарь, просмотр словаря и отказ при ошибочном действии. '
     'Именно они образуют минимальный рабочий цикл: записать термин, посмотреть, '
     'что записано, и получить понятный отказ при нарушении правил. Функции и их '
     'адреса приведены в таблице 1.')

make_table(
    ['Функция', 'Кто это делает', 'Что происходит', 'Адрес'],
    [
        ('Добавить термин в словарь', 'Пользователь (обучающийся)', 'Изменение данных', '/terms/new'),
        ('Посмотреть словарь терминов', 'Пользователь (обучающийся)', 'Просмотр', '/terms'),
        ('Открыть карточку термина', 'Пользователь (обучающийся)', 'Просмотр', '/terms/1'),
        ('Добавить термин-дубликат', 'Пользователь (обучающийся)', 'Отказ', '/terms/new'),
    ])
caption('Таблица 1 — Три главные функции проекта')
doc.add_paragraph()

# ---------- 2. Что реализовано ----------
h('2. Что реализовано')
para('В работе реализованы четыре страницы, связанные общей навигацией в шапке. '
     'Отметка о реализованном приведена в таблице 2.')

make_table(
    ['Функция', 'Реализовано', 'Адрес'],
    [
        ('Создание или изменение (добавление термина)', 'Да', '/terms/new'),
        ('Просмотр списка (словарь терминов)', 'Да', '/terms'),
        ('Карточка записи (один термин)', 'Да', '/terms/1'),
        ('Отказ или ошибка (дубликат, пустые поля, нет записи)', 'Да', '/terms/new, /terms/99'),
    ])
caption('Таблица 2 — Реализованные функции')
doc.add_paragraph()

# ---------- 3. Структура проекта ----------
h('3. Структура проекта')
para('Файлы проекта разложены по папкам в соответствии с принятыми у Flask соглашениями. '
     'Дерево файлов:')
for line in ['lab2/',
             '  app.py            обработчики маршрутов (три функции)',
             '  requirements.txt  зависимости (Flask==3.0.3)',
             '  Dockerfile        сборка образа',
             '  README.md         описание и команды запуска',
             '  templates/        шаблоны страниц (Jinja2)',
             '    base.html       общий шаблон: шапка и навигация',
             '    index.html      главная страница',
             '    terms.html      список терминов',
             '    term_form.html  форма добавления термина',
             '    term_detail.html карточка термина',
             '    error.html      страница отказа',
             '  data/',
             '    terms.json      демо-данные (словарь терминов)',
             '  screenshots/      скриншоты сценариев']:
    p = para(line, indent=False, size=12)
    p.paragraph_format.left_indent = Cm(1.25)
    p.paragraph_format.line_spacing = 1.0

para('Страницы рисует встроенный шаблонизатор Jinja2, который поставляется с Flask: '
     'общий шаблон base.html содержит шапку с названием продукта и меню, остальные '
     'шаблоны наследуют его и заполняют содержимым. Отдельное фронтенд-приложение '
     '(Vue, React) в работе не используется.')

# ---------- 4. Данные ----------
h('4. Откуда берутся данные')
para('База данных в этой работе не поднималась: выбранный стек (Flask) запускается без '
     'неё. Данные хранятся в JSON-файле data/terms.json — форма добавления дописывает '
     'файл, список и карточка читают из него. Отдельное хранение в контейнере базы '
     'данных запланировано в следующей лабораторной работе.')

# ---------- 5. Сценарии ----------
h('5. Успешный сценарий и отказ')
para('Успешный сценарий: пользователь открывает форму «Добавить термин», вводит термин, '
     'перевод и отрасль, система сохраняет запись и показывает карточку нового термина; '
     'термин появляется в общем списке. Скриншоты приведены на рисунках 1–3.')

p = center(doc.add_paragraph())
p.add_run().add_picture(BASE + r'\screenshots\02-term-added.png', width=Cm(15))
caption('Рисунок 1 — Карточка только что добавленного термина (успешный сценарий)')

doc.add_paragraph()
p = center(doc.add_paragraph())
p.add_run().add_picture(BASE + r'\screenshots\03-term-list.png', width=Cm(15))
caption('Рисунок 2 — Словарь терминов: новый термин появился в списке')

para('Ошибочный сценарий: пользователь пытается добавить термин, который уже есть '
     'в словаре (без учёта регистра). Система не сохраняет дубликат и показывает '
     'страницу отказа с описанием, что пытались сделать и почему операция отклонена '
     '(рисунок 3). Дополнительные отказы: пустые обязательные поля (HTTP 400) и '
     'обращение к несуществующей записи /terms/99 (HTTP 404) — оба также выводят '
     'страницу отказа.')

doc.add_paragraph()
p = center(doc.add_paragraph())
p.add_run().add_picture(BASE + r'\screenshots\04-rejected.png', width=Cm(15))
caption('Рисунок 3 — Страница отказа при попытке добавить дубликат')

# ---------- 6. Публикация ----------
h('6. Обновление контейнера')
para('По-прежнему один контейнер, без docker-compose. Новый образ собран под две '
     'платформы (Intel и ARM) и опубликован в Docker Hub с версией 0.0.2: '
     'https://hub.docker.com/r/tapkinadel/mispisit-lab1. В разделе «Запуск» в README '
     'лежат команды, которыми проект открывает другой человек:')
for line in ['docker pull tapkinadel/mispisit-lab1:0.0.2',
             'docker run --rm -p 8080:8080 tapkinadel/mispisit-lab1:0.0.2']:
    p = para(line, indent=False, size=12)
    p.paragraph_format.left_indent = Cm(1.25)
para('Изменения этой работы не коммитились сразу в основную ветку: они выполнены в '
     'ветке lab2 и отправлены в репозиторий. Pull Request в основную ветку: '
     'https://github.com/TapkiNadenb/wordmaster/pull/1')

# ---------- Заключение ----------
h('Заключение')
para('В ходе лабораторной работы для системы WordMaster выбраны и реализованы три '
     'главные функции: добавление термина в словарь (изменение данных), просмотр '
     'словаря и карточки термина (просмотр), отказ при дубликате и других ошибочных '
     'действиях. Проект разложен по папкам по соглашениям Flask, страницы собраны '
     'шаблонизатором Jinja2 и связаны навигацией. Данные временно хранятся в JSON-файле. '
     'Обновлённый образ версии 0.0.2 собран под платформы Intel и ARM, опубликован '
     'в Docker Hub, изменения оформлены отдельной веткой с Pull Request. Преподаватель '
     'может выполнить команды из README и увидеть успешный сценарий и отказ.')

doc.save(BASE + r'\МиСПИСИТ-ИСТбд-41-Всеволод-Костригин-Лаб-2.docx')
print('saved')
