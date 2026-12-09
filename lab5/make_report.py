# -*- coding: utf-8 -*-
"""Генерация отчёта по ЛР-5 (DOCX)."""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

BASE = r'D:\python\wordmaster-lab1\lab5'
PR_LINK = 'https://github.com/TapkiNadenb/wordmaster/pull/4'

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
p = center(doc.add_paragraph('Отчет по лабораторной работе №5'))
p.runs[0].font.bold = True
p = center(doc.add_paragraph('Тема: «Уведомление или наблюдение за системой»'))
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
     'приборостроение). В четвёртой работе три функции получили оформленный интерфейс, '
     'но процесс обрывался на главном действии: пользователь не узнавал, что событие '
     'произошло. В этой работе выбрано одно следствие процесса — уведомление человеку '
     'о добавлении термина в словарь — и оно показано в запущенной версии 0.0.5.')

# ---------- 1. Выбор события ----------
h('1. Выбранное событие')
para('Действие из трёх функций второй работы: добавление термина в словарь. Комy '
     'нужно узнать: самому пользователю — без подтверждения процесс пополнения '
     'словаря неполон, пользователь не уверен, что запись сохранена. Выбран вариант '
     '«уведомление человеку»: одно сообщение о совершённом действии. Второй вариант — '
     '«наблюдение за системой» (экран состояния, метрики Prometheus и Grafana) — '
     'сейчас не требуется: у системы нет настоящих пользователей, событие одно, и '
     'здоровье контейнеров видно через docker compose ps; наблюдение понадобится '
     'при появлении пользователей и нагрузки.')
para('Канал уведомления: по-настоящему проекту нужен push на телефон (система '
     'задумана как мобильное приложение), но телефон к проверке не подключается и '
     'нужны токены, которые в репозиторий не кладут. SMS и мессенджеры (Telegram) '
     'тоже требуют договора, номера и токенов. Поэтому в этой работе собран канал, '
     'который преподаватель видит в браузере, — внутреннее уведомление на странице '
     'того же приложения.')
para('Событие отличается от бумаги третьего курса: там планировались push-уведомления '
     'о необходимости повторения терминов по алгоритму интервалов. Повторений в '
     'системе пока нет, а подтверждение совершённого действия нужно уже сейчас, '
     'поэтому уведомление привязано к добавлению термина; напоминания о повторении '
     'появятся вместе с функцией тренировок. Решение приведено в таблице 1.')

make_table(
    ['Действие из трёх функций', 'Кому или зачем', 'Выбранный вариант', 'Что увидит преподаватель', 'Что не делали'],
    [('Добавление термина в словарь', 'Пользователю: подтверждение, что запись сохранена',
      'Уведомление', 'На странице «Уведомления»: сообщение «Термин … добавлен в словарь», ссылка на запись, статус «новое»',
      'Экран наблюдения, worker, Prometheus')],
    font_size=10)
caption('Таблица 1 — Выбранное событие')
doc.add_paragraph()

para('Новая сущность события — таблица notifications (таблица 2). Она появилась из '
     'поведения системы: сообщение новое и ещё не прочитано, то есть таблица '
     'работает как очередь со статусом. Структуру создаёт само приложение при '
     'запуске тем же способом, что и таблицы третьей работы (CREATE TABLE IF NOT '
     'EXISTS), поэтому обновление версии не трогает существующие записи.')

make_table(
    ['Таблица', 'Поля', 'Откуда взялась'],
    [('notifications', 'сообщение (что произошло), ссылка на запись (term_id), время создания, статус (новое/прочитано)',
      'Новая, в третьей работе её не было')],
    font_size=11)
caption('Таблица 2 — Поля новой сущности')
doc.add_paragraph()

# ---------- 2. Событие на экране ----------
h('2. Событие на экране')
para('Новый экран «Уведомления» доступен по адресу /notifications и из навигации '
     'в шапке каждой страницы, оформление то же, что в четвёртой работе. До действия '
     'экран пустой (рисунок 1). После добавления термина на нём появляется одно '
     'сообщение: что произошло, какая запись его вызвала (ссылка на карточку термина), '
     'время и статус «новое» (рисунок 2). При повторном открытии страницы статус '
     'меняется на «прочитано». Сообщение связано с конкретной записью в базе, а не '
     'с заготовленной фразой: оно появляется только после действия и исчезает '
     'только вместе с записью. Три функции и отказ второй работы по-прежнему '
     'открываются.')

doc.add_paragraph()
p = center(doc.add_paragraph())
p.add_run().add_picture(BASE + r'\screenshots\01-notifications-before.png', width=Cm(15))
caption('Рисунок 1 — Экран уведомлений до действия: сообщений нет')

doc.add_paragraph()
p = center(doc.add_paragraph())
p.add_run().add_picture(BASE + r'\screenshots\02-notifications-after.png', width=Cm(15))
caption('Рисунок 2 — После добавления термина: сообщение, запись и статус «новое»')

# ---------- 3. Запуск ----------
h('3. Запуск одной командой')
para('docker-compose.yml остался как в четвёртой работе: строка name '
     '(mispisit-kostrigin), том dbdata, сервис db (postgres:16), подключение '
     'приложения к базе по имени сервиса db через переменную окружения DATABASE_URL, '
     'ожидание готовности базы через healthcheck. Изменился только тег образа '
     'приложения на 0.0.5. Строки build нет, новых сервисов не добавлено, порт базы '
     'наружу не публикуется. Текст файла:')

compose = '''name: mispisit-kostrigin

services:
  app:
    image: tapkinadel/mispisit-lab1:0.0.5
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

para('Проверено: после docker compose up -d версия 0.0.5, уведомлений нет; после '
     'добавления термина сообщение видно; после docker compose down и повторного '
     'docker compose up -d без флага -v запись и уведомление сохраняются в томе '
     'dbdata.')

# ---------- 4. Публикация ----------
h('4. Образ и команды запуска')
para('Образ версии 0.0.5 опубликован в Docker Hub под платформу linux/amd64, как '
     'требует работа для запуска на сервере Intel; прежние теги не перезаписывались. '
     'Блок, который преподаватель копирует для проверки:')
for line in ['Репозиторий: https://github.com/TapkiNadenb/wordmaster',
             'Ветка: lab5',
             'Pull Request: ' + PR_LINK,
             'Образ: tapkinadel/mispisit-lab1:0.0.5',
             '',
             'git clone -b lab5 https://github.com/TapkiNadenb/wordmaster',
             'cd wordmaster',
             'docker compose up -d']:
    p = para(line, indent=False, size=12)
    p.paragraph_format.first_line_indent = Cm(1.25)

# ---------- Заключение ----------
h('Заключение')
para('В ходе лабораторной работы для системы WordMaster выбран вариант «уведомление '
     'человеку»: после добавления термина приложение создаёт запись в новой таблице '
     'notifications (очередь со статусом «новое/прочитано»), и сообщение со ссылкой '
     'на запись видно на экране «Уведомления». До действия экран пуст, после действия '
     'видно, что произошло и какая запись это вызвала. Второй вариант — наблюдение за '
     'системой — рассмотрен и обоснованно отложён до появления пользователей. Версия '
     '0.0.5 опубликована, проект поднимается одной командой docker compose up -d '
     'вместе с базой, изменения оформлены веткой lab5 с Pull Request.')

doc.save(BASE + r'\МиСПИСИТ-ИСТбд-41-Всеволод-Костригин-Лаб-5.docx')
print('saved')
