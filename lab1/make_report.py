# -*- coding: utf-8 -*-
"""Генерация отчёта по ЛР-1 (DOCX)."""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

doc = Document()

# Базовый шрифт Times New Roman 14
style = doc.styles['Normal']
style.font.name = 'Times New Roman'
style.font.size = Pt(14)
style.paragraph_format.first_line_indent = Cm(1.25)
style.paragraph_format.line_spacing = 1.15

def center(p):
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    return p

def h(text, level=1):
    p = doc.add_heading(text, level=level)
    p.paragraph_format.first_line_indent = Cm(0)
    for r in p.runs:
        r.font.color.rgb = RGBColor(0, 0, 0)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(14 if level > 0 else 16)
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
p = center(doc.add_paragraph('Отчет по лабораторной работе №1'))
p.runs[0].font.bold = True
p = center(doc.add_paragraph('Тема: «Выбор технологической платформы и первая страница проекта»'))
p.runs[0].font.bold = True
p = center(doc.add_paragraph('Программный продукт: WordMaster'))
p.runs[0].font.bold = True

for _ in range(4):
    doc.add_paragraph()

p = doc.add_paragraph('Выполнил: студент')
p.paragraph_format.first_line_indent = Cm(0)
p.paragraph_format.left_indent = Cm(9)
p = doc.add_paragraph('гр. ИСТбд-41')
p.paragraph_format.first_line_indent = Cm(0)
p.paragraph_format.left_indent = Cm(9)
p = doc.add_paragraph('Костригин В. Д.')
p.paragraph_format.first_line_indent = Cm(0)
p.paragraph_format.left_indent = Cm(9)
p = doc.add_paragraph('Проверил:')
p.paragraph_format.first_line_indent = Cm(0)
p.paragraph_format.left_indent = Cm(9)
p = doc.add_paragraph('Баженов Д. В.')
p.paragraph_format.first_line_indent = Cm(0)
p.paragraph_format.left_indent = Cm(9)

doc.add_paragraph()
doc.add_paragraph()
p = center(doc.add_paragraph('Ульяновск, 2026 г.'))
for r in p.runs:
    r.font.size = Pt(12)

doc.add_page_break()

# ---------- 1. Выбор способа разработки ----------
h('1. Выбор способа разработки проекта')
para('Проект WordMaster, спроектированный на третьем курсе, представляет собой '
     'информационную систему для изучения технического английского языка по отраслям '
     '(авиастроение, программирование, приборостроение). На первом этапе реализации '
     'рассматривались четыре способа разработки. Результат выбора представлен в таблице 1.')

table = doc.add_table(rows=5, cols=3)
table.style = 'Table Grid'
table.alignment = WD_TABLE_ALIGNMENT.CENTER
hdr = table.rows[0].cells
for i, t in enumerate(['Способ', 'Берём или нет', 'Почему']):
    hdr[i].text = ''
    r = hdr[i].paragraphs[0].add_run(t)
    r.font.bold = True
    r.font.size = Pt(12)
rows = [
    ('Чистый язык', 'Нет',
     'Разработка на «голом» Python без библиотек потребует вручную реализовывать HTTP-сервер, '
     'маршрутизацию и шаблонизацию страниц. Это лишний объём работы и источник ошибок, '
     'для учебного веб-проекта нецелесообразно.'),
    ('Язык и библиотеки', 'Нет',
     'Набор отдельных пакетов (http-сервер, шаблонизатор) не даёт готовой структуры проекта: '
     'маршруты, обработка запросов и организация кода пришлось бы проектировать самостоятельно. '
     'Фреймворк уже содержит эти решения.'),
    ('Фреймворк', 'Да — Flask 3.0.3',
     'Лёгкий Python-фреймворк с встроенным сервером разработки, маршрутизацией и шаблонизатором '
     'Jinja2. Проект начинается с одной страницы и далее расширяется до полноценной системы '
     '(словарь, тренировки, статистика), Flask масштабируется под эти задачи и хорошо упаковывается в Docker.'),
    ('Готовый продукт', 'Нет',
     'CMS или CRM (WordPress, Bitrix24) рассчитаны на контентные и бизнес-процессы. '
     'Специфическая логика интервальных повторений, отраслевых словарей и алгоритмов '
     'тренировок в готовом продукте не реализуется без глубокой доработки.'),
]
for i, (a, b, c) in enumerate(rows, start=1):
    cells = table.rows[i].cells
    for j, t in enumerate((a, b, c)):
        cells[j].text = ''
        r = cells[j].paragraphs[0].add_run(t)
        r.font.size = Pt(11)
        if j == 1 and t.startswith('Да'):
            r.font.bold = True

p = center(doc.add_paragraph('Таблица 1 — Выбор способа разработки'))
for r in p.runs:
    r.font.size = Pt(12)
doc.add_paragraph()

para('Выбран фреймворк Flask 3.0.3 на языке Python. Это соответствует характеру проекта: '
     'система является веб-приложением с серверной логикой, а лёгкий каркас Flask позволяет '
     'начать с первой страницы и постепенно добавлять модули (словарь терминов, тренировки, '
     'статистика), не меняя технологическую платформу.')

# ---------- 2. Устанавливаемые компоненты ----------
h('2. Устанавливаемые компоненты')
para('Для выбранного способа разработки требуются компоненты, представленные в таблице 2. '
     'Версии зафиксированы в файле зависимостей requirements.txt, который используется '
     'при сборке Docker-образа.')

table2 = doc.add_table(rows=4, cols=3)
table2.style = 'Table Grid'
table2.alignment = WD_TABLE_ALIGNMENT.CENTER
hdr = table2.rows[0].cells
for i, t in enumerate(['Компонент', 'Версия', 'Зачем нужен']):
    hdr[i].text = ''
    r = hdr[i].paragraphs[0].add_run(t)
    r.font.bold = True
    r.font.size = Pt(12)
rows2 = [
    ('Python', '3.11', 'Язык реализации приложения; базовый образ python:3.11-slim в Dockerfile.'),
    ('Flask', '3.0.3', 'Веб-фреймворк: HTTP-сервер, маршрутизация, шаблонизатор Jinja2 для первой страницы.'),
    ('Jinja2', '3.1.4', 'Шаблонизатор (зависимость Flask): подстановка названия, описания и версии в HTML-страницу.'),
]
for i, (a, b, c) in enumerate(rows2, start=1):
    cells = table2.rows[i].cells
    for j, t in enumerate((a, b, c)):
        cells[j].text = ''
        r = cells[j].paragraphs[0].add_run(t)
        r.font.size = Pt(11)

p = center(doc.add_paragraph('Таблица 2 — Устанавливаемые компоненты'))
for r in p.runs:
    r.font.size = Pt(12)
doc.add_paragraph()

para('Содержимое файла requirements.txt:')
p = para('Flask==3.0.3', indent=False, size=12)
p.paragraph_format.left_indent = Cm(1.25)
para('Пакеты устанавливаются внутрь образа командой pip install -r requirements.txt '
     'при сборке контейнера, отдельная установка на компьютер преподавателя не требуется.')

# ---------- 3. Первая страница проекта ----------
h('3. Первая страница проекта')
para('Первая страница реализована как маршрут «/» Flask-приложения (файл app.py) и шаблон '
     'templates/index.html. Страница выводит четыре строки: название продукта WordMaster; '
     'описание — для кого система и что она делает; версию 0.0.1; строку «Разработка продолжается». '
     'Страница показывается запущенным приложением, а не является статичным HTML-файлом.')
para('Внешний вид страницы после запуска контейнера приведён на рисунке 1.')

p = center(doc.add_paragraph())
p.add_run().add_picture(r'D:\python\wordmaster-lab1\screenshot.png', width=Cm(15))
p = center(doc.add_paragraph('Рисунок 1 — Первая страница проекта WordMaster'))
for r in p.runs:
    r.font.size = Pt(12)

# ---------- 4. Контейнеризация и публикация ----------
h('4. Контейнеризация и публикация образа')
para('Приложение упаковано в Docker-образ на базе python:3.11-slim. Текст Dockerfile:')

dockerfile = '''FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8080

CMD ["python", "app.py"]'''
for line in dockerfile.split('\n'):
    p = para(line, indent=False, size=11)
    p.paragraph_format.left_indent = Cm(1.25)
    p.paragraph_format.line_spacing = 1.0

para('Образ собран локально и опубликован в открытом реестре Docker Hub: '
     'https://hub.docker.com/r/tapkinadel/mispisit-lab1. '
     'Репозиторий проекта: https://github.com/TapkiNadenb/wordmaster. '
     'Команды для запуска преподавателем:')
for line in ['docker pull tapkinadel/mispisit-lab1:0.0.1',
             'docker run --rm -p 8080:8080 tapkinadel/mispisit-lab1:0.0.1']:
    p = para(line, indent=False, size=12)
    p.paragraph_format.left_indent = Cm(1.25)
para('После выполнения второй команды страница открывается по адресу http://localhost:8080.')

# ---------- Заключение ----------
h('Заключение')
para('В ходе лабораторной работы выбрана технологическая платформа проекта WordMaster — '
     'фреймворк Flask 3.0.3 на языке Python 3.11; для остальных способов разработки '
     'обоснован отказ. Зафиксированы версии устанавливаемых компонентов в файле requirements.txt. '
     'Реализована первая страница проекта, показывающая название, описание, версию 0.0.1 и строку '
     '«Разработка продолжается». Приложение упаковано в Docker-образ и опубликовано в Docker Hub, '
     'страница проверена запуском контейнера и открывается в браузере по адресу http://localhost:8080.')

doc.save(r'D:\python\wordmaster-lab1\Отчет-МиСПИСИТ-ИСТбд-41-Костригин-Лаб-1.docx')
print('saved')
