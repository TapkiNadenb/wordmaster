# -*- coding: utf-8 -*-
"""Генерация отчёта по ЛР-6 (DOCX)."""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

BASE = r'D:\python\wordmaster-lab1\lab6'
PR_LINK = 'https://github.com/TapkiNadenb/wordmaster/pull/5'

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
p = center(doc.add_paragraph('Отчет по лабораторной работе №6'))
p.runs[0].font.bold = True
p = center(doc.add_paragraph('Тема: «Выпуск новой версии: миграция базы, резервная копия '
                             'и восстановление»'))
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
     'приборостроение). В пятой работе в базе уже лежат записи словаря и события '
     'уведомлений. В этой работе выпускается версия 0.0.6 поверх заполненной базы: '
     'структура меняется миграциями Alembic, а не созданием таблиц при старте; перед '
     'обновлением снимается резервная копия, из которой систему можно восстановить '
     'после полной очистки базы. Изменение данных: у термина появилось необязательное '
     'поле «Пример использования».')

# ---------- 1. План выпуска ----------
h('1. План выпуска версии 0.0.6')
para('Изменение данных: новое поле example («Пример использования») у термина — '
     'фраза из технической документации, показывающая, как термин используется '
     'профессионально. Поле видно в форме добавления, в списке и в карточке термина. '
     'Записи, созданные до обновления, получают пустое значение (на экранах — «—»). '
     'Изменение возвращает черту модели данных третьего курса: контекстный пример '
     'использования термина был в требовании FR-15, но до этой версии не дошёл. '
     'Порядок выпуска приведён в таблице 1.')

make_table(
    ['Шаг', 'Что происходит', 'Что делать, если шаг не удался'],
    [('1', 'Снимаем резервную копию базы: docker compose run --rm backup',
      'Не обновляемся, пока копии нет'),
     ('2', 'Поднимаем образ 0.0.6: git checkout lab6 && docker compose up -d',
      'Возвращаем образ 0.0.5 (тег не перезаписан)'),
     ('3', 'Приложение применяет миграции 001 и 002 при запуске',
      'Восстанавливаем базу из копии (restore) и возвращаем образ 0.0.5'),
     ('4', 'Проверяем: прежние записи на месте, новое поле видно со значением по умолчанию',
      'Тот же откат: restore + образ 0.0.5')],
    font_size=11)
caption('Таблица 1 — План выпуска с откатом')
doc.add_paragraph()

para('Откат возможен, потому что теги прошлых версий (0.0.1–0.0.5) не перезаписаны '
     'и образ 0.0.5 по-прежнему скачивается.')
para('Журнал изменений во все версии записан в файле CHANGELOG.md в корне '
     'репозитория:')
for line in ['0.0.1 — выбор платформы (Python 3.11, Flask 3.0.3), первая страница в Docker;',
             '0.0.2 — три главные функции: добавление термина, просмотр словаря, отказ при дубликате;',
             '0.0.3 — данные перенесены в PostgreSQL 16, запуск приложения и базы одной командой;',
             '0.0.4 — интерфейс на Bootstrap 5, единая навигация;',
             '0.0.5 — уведомление о добавлении термина, таблица notifications;',
             '0.0.6 — поле «Пример использования», миграции Alembic, резервная копия и восстановление.']:
    p = para(line, indent=False, size=12)
    p.paragraph_format.first_line_indent = Cm(1.25)
doc.add_paragraph()

para('Если пользователей станет много, две копии приложения одновременно мешает '
     'запустить то, что миграции применяются при старте приложения: две копии '
     'одновременно попытаются изменить структуру базы, и без распределённой '
     'блокировки шаги могут наложиться друг на друга. Кроме того, уведомления '
     'помечаются «прочитано» при открытии страницы без учёта того, кто именно '
     'их читает, — при двух копиях один и тот же статус стал бы общим для всех '
     'запросов. Для нескольких копий нужно выносить применение миграций в отдельный '
     'шаг деплоя, а статусы уведомлений привязывать к пользователю.')

# ---------- 2. Миграции ----------
h('2. Переход на миграции')
para('Инструмент миграций — Alembic 1.14.0 (записан в requirements.txt), принятый '
     'для платформы Flask. До этой работы таблицы создавал код при старте; теперь '
     'этот код убран, а структуру создают и меняют две миграции, которые приложение '
     'применяет само при запуске (alembic upgrade head). Миграции написаны на SQL '
     'через op.execute — ORM не используется, драйвер остаётся psycopg.')
para('Первая миграция (001_initial) описывает структуру пятой работы: таблицы '
     'industries, terms и notifications. На базе пятой работы эти таблицы уже '
     'существуют, поэтому миграция написана идемпотентно: CREATE TABLE IF NOT '
     'EXISTS и INSERT ... ON CONFLICT DO NOTHING. Благодаря этому она не падает '
     'на заполненной базе пятой работы и одновременно поднимает пустую базу с '
     'нуля; после прохождения Alembic записывает шаг в служебную таблицу '
     'alembic_version, и повторный запуск её пропускает.')
para('Вторая миграция (002_term_example) добавляет поле example в terms: '
     'ALTER TABLE terms ADD COLUMN IF NOT EXISTS example VARCHAR(500). Записи, '
     'созданные до обновления, получают значение NULL — на экранах показывается '
     '«—». На главной странице версия 0.0.6.')

# ---------- 3. Копия и восстановление ----------
h('3. Резервная копия и восстановление')
para('Копия — логическая, горячая, полная: pg_dump выгружает данные командами базы, '
     'пока она работает и принимает запросы. В docker-compose.yml добавлены два '
     'служебных сервиса — backup и restore. Они берут тот же образ postgres:16, '
     'что и база: программы копирования в нём уже есть. У сервисов есть profiles '
     '["tools"], поэтому при обычном docker compose up -d они не запускаются; '
     'вызываются отдельной командой. Копия ложится в папку backup рядом с '
     'docker-compose.yml; папка внесена в .gitignore — копии с данными в '
     'репозиторий не кладут. У базы обязательный healthcheck: backup и restore '
     'ждут, пока база начнёт принимать подключения (condition: service_healthy). '
     'Текст docker-compose.yml:')

compose = '''name: mispisit-kostrigin

services:
  app:
    image: tapkinadel/mispisit-lab1:0.0.6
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

  backup:
    image: postgres:16
    profiles: ["tools"]
    environment:
      PGPASSWORD: app
    volumes:
      - ./backup:/backup
    command: pg_dump -h db -U app -d app --clean --if-exists -f /backup/app.sql
    depends_on:
      db:
        condition: service_healthy

  restore:
    image: postgres:16
    profiles: ["tools"]
    environment:
      PGPASSWORD: app
    volumes:
      - ./backup:/backup
    command: psql -h db -U app -d app -f /backup/app.sql
    depends_on:
      db:
        condition: service_healthy

volumes:
  dbdata:'''
for line in compose.split('\n'):
    p = para(line, indent=False, size=10)
    p.paragraph_format.first_line_indent = Cm(1.25)
    p.paragraph_format.line_spacing = 1.0

para('Проверка выпуска. На базе версии 0.0.5 создана запись. После перехода на '
     'ветку lab6 и docker compose up -d приложение применило миграции: прежняя '
     'запись на месте, у неё в новом поле «Пример использования» значение по '
     'умолчанию «—»; новая запись заполнена с примером (рисунок 1). Затем '
     'выполнены: docker compose run --rm backup (файл backup/app.sql), '
     'docker compose down -v (база полностью очищена), docker compose up -d db, '
     'docker compose run --rm restore и docker compose up -d. После восстановления '
     'та же запись снова видна (рисунок 2). Миграции заново не применяются: '
     'копия содержит таблицу alembic_version с отметкой о применённых шагах.')

doc.add_paragraph()
p = center(doc.add_paragraph())
p.add_run().add_picture(BASE + r'\screenshots\01-after-update.png', width=Cm(15))
caption('Рисунок 1 — После обновления до 0.0.6: прежняя запись на месте, новое '
        'поле видно (у старой записи «—», у новой — пример)')

doc.add_paragraph()
p = center(doc.add_paragraph())
p.add_run().add_picture(BASE + r'\screenshots\02-after-restore.png', width=Cm(15))
caption('Рисунок 2 — Та же запись после docker compose down -v и восстановления '
        'из копии')

# ---------- 4. Публикация ----------
h('4. Образ и команды проверки')
para('Образ версии 0.0.6 опубликован в Docker Hub под платформу linux/amd64; теги '
     'прошлых версий не перезаписаны — на них держится откат. Строка name в '
     'docker-compose.yml та же, что в пятой работе, поэтому версия встаёт на тот '
     'же том dbdata. README ветки lab6 содержит полное описание системы: что это '
     'за система, все её функции и правила процесса. Блок, который преподаватель '
     'копирует для проверки:')
for line in ['Репозиторий: https://github.com/TapkiNadenb/wordmaster',
             'Ветка: lab6',
             'Pull Request: ' + PR_LINK,
             'Образ: tapkinadel/mispisit-lab1:0.0.6',
             '',
             'git clone -b lab5 https://github.com/TapkiNadenb/wordmaster',
             'cd wordmaster',
             'docker compose up -d',
             '',
             'git checkout lab6',
             'docker compose up -d',
             '',
             'docker compose run --rm backup',
             'docker compose down -v',
             'docker compose up -d db',
             'docker compose run --rm restore',
             'docker compose up -d']:
    p = para(line, indent=False, size=12)
    p.paragraph_format.first_line_indent = Cm(1.25)

# ---------- Заключение ----------
h('Заключение')
para('В ходе лабораторной работы спроектирован и показан выпуск версии 0.0.6 '
     'системы WordMaster поверх заполненной базы пятой работы. Структура базы '
     'переведена на миграции Alembic: первая миграция идемпотентно описывает '
     'структуру пятой работы и встаёт на существующую базу, вторая добавляет поле '
     '«Пример использования» со значением по умолчанию для прежних записей. '
     'Добавлены служебные сервисы backup и restore: логическая горячая копия '
     'снимается одной командой, а после полной очистки базы (docker compose down -v) '
     'записи возвращаются из копии, при этом миграции не применяются заново. '
     'Составлен план выпуска с откатом, журнал CHANGELOG.md по всем версиям и '
     'полное описание системы в README. Изменения оформлены веткой lab6 с Pull Request.')

doc.save(BASE + r'\МиСПИСИТ-ИСТбд-41-Всеволод-Костригин-Лаб-6.docx')
print('saved')
