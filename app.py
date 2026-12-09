from flask import Flask, render_template

app = Flask(__name__)

PROJECT_NAME = "WordMaster"
PROJECT_DESCRIPTION = ("Система для изучения технического английского языка "
                       "по отраслям: авиастроение, программирование, приборостроение. "
                       "Помогает специалистам и студентам запоминать профессиональную "
                       "терминологию с помощью интервальных повторений и тренировок.")
PROJECT_VERSION = "0.0.1"


@app.route('/')
def index():
    return render_template('index.html',
                           name=PROJECT_NAME,
                           description=PROJECT_DESCRIPTION,
                           version=PROJECT_VERSION)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
