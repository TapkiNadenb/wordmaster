import json
import os

from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

PROJECT_NAME = "WordMaster"
PROJECT_VERSION = "0.0.2"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, 'data', 'terms.json')


def load_terms():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_terms(terms):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(terms, f, ensure_ascii=False, indent=4)


@app.route('/')
def index():
    return render_template('index.html',
                           name=PROJECT_NAME,
                           version=PROJECT_VERSION,
                           terms_count=len(load_terms()))


@app.route('/terms')
def term_list():
    terms = load_terms()
    return render_template('terms.html',
                           name=PROJECT_NAME,
                           version=PROJECT_VERSION,
                           terms=terms)


@app.route('/terms/new', methods=['GET', 'POST'])
def add_term():
    if request.method == 'POST':
        term_text = request.form.get('term', '').strip()
        translation = request.form.get('translation', '').strip()
        industry = request.form.get('industry', '').strip()

        if not term_text or not translation:
            return render_template('error.html',
                                   name=PROJECT_NAME,
                                   version=PROJECT_VERSION,
                                   attempted=f"добавить термин '{term_text or 'без названия'}'",
                                   reason="не заполнены обязательные поля: термин и перевод."), 400

        terms = load_terms()
        for t in terms:
            if t['term'].lower() == term_text.lower():
                return render_template('error.html',
                                       name=PROJECT_NAME,
                                       version=PROJECT_VERSION,
                                       attempted=f"добавить термин '{term_text}'",
                                       reason="такой термин уже есть в словаре. "
                                              "Система не сохраняет дубликаты."), 409

        new_id = max((t['id'] for t in terms), default=0) + 1
        terms.append({'id': new_id,
                      'term': term_text,
                      'translation': translation,
                      'industry': industry})
        save_terms(terms)
        return redirect(url_for('term_detail', term_id=new_id))

    return render_template('term_form.html',
                           name=PROJECT_NAME,
                           version=PROJECT_VERSION)


@app.route('/terms/<int:term_id>')
def term_detail(term_id):
    for t in load_terms():
        if t['id'] == term_id:
            return render_template('term_detail.html',
                                   name=PROJECT_NAME,
                                   version=PROJECT_VERSION,
                                   term=t)
    return render_template('error.html',
                           name=PROJECT_NAME,
                           version=PROJECT_VERSION,
                           attempted=f"открыть термин №{term_id}",
                           reason="термин с таким номером не найден в словаре."), 404


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
