import os
import time

import psycopg
from alembic import command
from alembic.config import Config
from flask import Flask, redirect, render_template, request, url_for
from psycopg.rows import dict_row

app = Flask(__name__)

PROJECT_NAME = "WordMaster"
PROJECT_VERSION = "0.0.7"

DATABASE_URL = os.environ.get('DATABASE_URL', 'postgres://app:app@localhost:5432/app')

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Сканворды: три отрасли, в каждой по 8 слов. Ответы — английские
# технические термины, подсказки — определения на русском.
CROSSWORDS = {
    'avia': {
        'title': 'Авиастроение',
        'words': [
            ('WING', 'Конструкция, создающая подъёмную силу'),
            ('FLAP', 'Закрылок: увеличивает подъёмную силу на взлёте'),
            ('RADAR', 'Система обнаружения воздушных объектов'),
            ('PILOT', 'Человек, управляющий воздушным судном'),
            ('RUDDER', 'Руль направления самолёта'),
            ('COCKPIT', 'Кабина экипажа'),
            ('TURBINE', 'Двигатель с вращающейся лопастной машиной'),
            ('FUSELAGE', 'Корпус летательного аппарата'),
        ],
    },
    'prog': {
        'title': 'Программирование',
        'words': [
            ('CODE', 'Исходный текст программы'),
            ('BUG', 'Ошибка в программе'),
            ('LOOP', 'Повторение блока команд'),
            ('ARRAY', 'Упорядоченная совокупность элементов одного типа'),
            ('STRING', 'Последовательность символов'),
            ('CURSOR', 'Указатель текущей позиции на экране'),
            ('KERNEL', 'Ядро операционной системы'),
            ('SERVER', 'Машина, обслуживающая запросы по сети'),
        ],
    },
    'prib': {
        'title': 'Приборостроение',
        'words': [
            ('DIAL', 'Циферблат прибора'),
            ('SCALE', 'Градуированная шкала измерений'),
            ('PROBE', 'Щуп для измерений без разрыва цепи'),
            ('VALVE', 'Устройство, регулирующее поток среды'),
            ('GAUGE', 'Измерительный прибор'),
            ('LEVER', 'Рычаг управления'),
            ('METER', 'Прибор для измерения расхода или расстояния'),
            ('SENSOR', 'Датчик: преобразует величину в сигнал'),
        ],
    },
}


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


def run_migrations():
    """Применяет миграции Alembic до последней версии."""
    cfg = Config(os.path.join(BASE_DIR, 'alembic.ini'))
    cfg.set_main_option('script_location', os.path.join(BASE_DIR, 'migrations'))
    command.upgrade(cfg, 'head')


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
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn:
        count = conn.execute('SELECT COUNT(*) AS cnt FROM terms').fetchone()['cnt']
        stats = conn.execute('''
            SELECT i.name, COUNT(t.id) AS cnt
            FROM industries i LEFT JOIN terms t ON t.industry_id = i.id
            GROUP BY i.id, i.name ORDER BY i.id
        ''').fetchall()
    return render_template('index.html',
                           name=PROJECT_NAME,
                           version=PROJECT_VERSION,
                           terms_count=count,
                           stats=stats)


@app.route('/terms')
def term_list():
    query = request.args.get('q', '').strip()
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn:
        if query:
            terms = conn.execute('''
                SELECT t.id, t.term, t.translation, t.example, i.name AS industry
                FROM terms t JOIN industries i ON i.id = t.industry_id
                WHERE t.term ILIKE %s OR t.translation ILIKE %s
                ORDER BY t.id
            ''', (f'%{query}%', f'%{query}%')).fetchall()
        else:
            terms = conn.execute('''
                SELECT t.id, t.term, t.translation, t.example, i.name AS industry
                FROM terms t JOIN industries i ON i.id = t.industry_id
                ORDER BY t.id
            ''').fetchall()
    return render_template('terms.html',
                           name=PROJECT_NAME,
                           version=PROJECT_VERSION,
                           terms=terms,
                           query=query)


@app.route('/terms/new', methods=['GET', 'POST'])
def add_term():
    industries = get_industries()

    if request.method == 'POST':
        term_text = request.form.get('term', '').strip()
        translation = request.form.get('translation', '').strip()
        industry_id = request.form.get('industry_id', '').strip()
        example = request.form.get('example', '').strip()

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
                'INSERT INTO terms (term, translation, industry_id, example) '
                'VALUES (%s, %s, %s, %s) RETURNING id',
                (term_text, translation, industry_id or industries[0]['id'],
                 example or None)).fetchone()[0]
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
            SELECT t.id, t.term, t.translation, t.example, i.name AS industry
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


@app.route('/crossword')
def crossword_list():
    return render_template('crossword_list.html',
                           name=PROJECT_NAME,
                           version=PROJECT_VERSION,
                           crosswords=CROSSWORDS)


@app.route('/crossword/<key>', methods=['GET', 'POST'])
def crossword_play(key):
    puzzle = CROSSWORDS.get(key)
    if puzzle is None:
        return render_template('error.html',
                               name=PROJECT_NAME,
                               version=PROJECT_VERSION,
                               attempted=f"открыть сканворд «{key}»",
                               reason="такого сканворда нет. Выберите один из трёх: авиастроение, "
                                      "программирование, приборостроение."), 404

    results = None
    score = None
    if request.method == 'POST':
        results = []
        score = 0
        for idx, (word, _clue) in enumerate(puzzle['words']):
            answer = ''.join(
                request.form.get(f'w{idx}_{pos}', '').strip().upper()
                for pos in range(len(word)))
            ok = answer == word
            results.append(ok)
            if ok:
                score += 1

    return render_template('crossword_play.html',
                           name=PROJECT_NAME,
                           version=PROJECT_VERSION,
                           key=key,
                           title=puzzle['title'],
                           words=puzzle['words'],
                           results=results,
                           score=score)


if __name__ == '__main__':
    wait_for_db()
    run_migrations()
    app.run(host='0.0.0.0', port=8080)
