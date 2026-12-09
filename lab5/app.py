import os
import time

import psycopg
from flask import Flask, redirect, render_template, request, url_for
from psycopg.rows import dict_row

app = Flask(__name__)

PROJECT_NAME = "WordMaster"
PROJECT_VERSION = "0.0.5"

DATABASE_URL = os.environ.get('DATABASE_URL', 'postgres://app:app@localhost:5432/app')

INDUSTRIES = ['авиастроение', 'программирование', 'приборостроение']


def wait_for_db(attempts=30, delay=2):
    """Повторяет подключение, пока база не начнёт принимать запросы."""
    last_error = None
    for _ in range(attempts):
        try:
            conn = psycopg.connect(DATABASE_URL)
            conn.close()
            return
        except psycopg.OperationalError as e:
            last_error = e
            time.sleep(delay)
    raise RuntimeError(f'База недоступна: {last_error}')


def init_schema():
    """Создаёт структуру базы и справочник отраслей при запуске."""
    with psycopg.connect(DATABASE_URL) as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS industries (
                id SERIAL PRIMARY KEY,
                name VARCHAR(100) NOT NULL UNIQUE
            )
        ''')
        conn.execute('''
            CREATE TABLE IF NOT EXISTS terms (
                id SERIAL PRIMARY KEY,
                term VARCHAR(200) NOT NULL,
                translation VARCHAR(300) NOT NULL,
                industry_id INTEGER NOT NULL REFERENCES industries(id)
            )
        ''')
        conn.execute('''
            CREATE TABLE IF NOT EXISTS notifications (
                id SERIAL PRIMARY KEY,
                term_id INTEGER NOT NULL REFERENCES terms(id),
                message VARCHAR(400) NOT NULL,
                status VARCHAR(20) NOT NULL DEFAULT 'новое',
                created_at TIMESTAMP NOT NULL DEFAULT now()
            )
        ''')
        for name in INDUSTRIES:
            conn.execute(
                'INSERT INTO industries (name) VALUES (%s) ON CONFLICT (name) DO NOTHING',
                (name,))
        conn.commit()


def get_industries():
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn:
        return conn.execute(
            'SELECT id, name FROM industries ORDER BY id').fetchall()


def find_duplicate(term_text):
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn:
        return conn.execute(
            'SELECT id FROM terms WHERE LOWER(term) = LOWER(%s)',
            (term_text,)).fetchone()


@app.route('/')
def index():
    with psycopg.connect(DATABASE_URL) as conn:
        count = conn.execute('SELECT COUNT(*) FROM terms').fetchone()[0]
    return render_template('index.html',
                           name=PROJECT_NAME,
                           version=PROJECT_VERSION,
                           terms_count=count)


@app.route('/terms')
def term_list():
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn:
        terms = conn.execute('''
            SELECT t.id, t.term, t.translation, i.name AS industry
            FROM terms t JOIN industries i ON i.id = t.industry_id
            ORDER BY t.id
        ''').fetchall()
    return render_template('terms.html',
                           name=PROJECT_NAME,
                           version=PROJECT_VERSION,
                           terms=terms)


@app.route('/terms/new', methods=['GET', 'POST'])
def add_term():
    industries = get_industries()

    if request.method == 'POST':
        term_text = request.form.get('term', '').strip()
        translation = request.form.get('translation', '').strip()
        industry_id = request.form.get('industry_id', '').strip()

        if not term_text or not translation:
            return render_template('error.html',
                                   name=PROJECT_NAME,
                                   version=PROJECT_VERSION,
                                   attempted=f"добавить термин '{term_text or 'без названия'}'",
                                   reason="не заполнены обязательные поля: термин и перевод."), 400

        if find_duplicate(term_text):
            return render_template('error.html',
                                   name=PROJECT_NAME,
                                   version=PROJECT_VERSION,
                                   attempted=f"добавить термин '{term_text}'",
                                   reason="такой термин уже есть в словаре. "
                                          "Система не сохраняет дубликаты."), 409

        with psycopg.connect(DATABASE_URL) as conn:
            new_id = conn.execute(
                'INSERT INTO terms (term, translation, industry_id) VALUES (%s, %s, %s) RETURNING id',
                (term_text, translation, industry_id or industries[0]['id'])).fetchone()[0]
            conn.execute(
                'INSERT INTO notifications (term_id, message) VALUES (%s, %s)',
                (new_id, f'Термин «{term_text}» добавлен в словарь.'))
            conn.commit()
        return redirect(url_for('term_detail', term_id=new_id))

    return render_template('term_form.html',
                           name=PROJECT_NAME,
                           version=PROJECT_VERSION,
                           industries=industries)


@app.route('/terms/<int:term_id>')
def term_detail(term_id):
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn:
        term = conn.execute('''
            SELECT t.id, t.term, t.translation, i.name AS industry
            FROM terms t JOIN industries i ON i.id = t.industry_id
            WHERE t.id = %s
        ''', (term_id,)).fetchone()
    if term is None:
        return render_template('error.html',
                               name=PROJECT_NAME,
                               version=PROJECT_VERSION,
                               attempted=f"открыть термин №{term_id}",
                               reason="термин с таким номером не найден в словаре."), 404
    return render_template('term_detail.html',
                           name=PROJECT_NAME,
                           version=PROJECT_VERSION,
                           term=term)


@app.route('/notifications')
def notifications():
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn:
        items = conn.execute('''
            SELECT n.id, n.message, n.status, n.created_at, t.id AS term_id, t.term
            FROM notifications n JOIN terms t ON t.id = n.term_id
            ORDER BY n.id DESC
        ''').fetchall()
        conn.execute("UPDATE notifications SET status = 'прочитано' WHERE status = 'новое'")
        conn.commit()
    return render_template('notifications.html',
                           name=PROJECT_NAME,
                           version=PROJECT_VERSION,
                           items=items)


if __name__ == '__main__':
    wait_for_db()
    init_schema()
    app.run(host='0.0.0.0', port=8080)
