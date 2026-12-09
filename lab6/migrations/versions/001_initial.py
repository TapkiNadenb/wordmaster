"""Исходная структура (версии 0.0.3-0.0.5).

Идемпотентна: CREATE TABLE IF NOT EXISTS, поэтому встаёт и на базе
пятой работы, где таблицы уже есть, и на пустой базе.
"""
from alembic import op

revision = '001_initial'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.execute('''
        CREATE TABLE IF NOT EXISTS industries (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100) NOT NULL UNIQUE
        )
    ''')
    op.execute('''
        CREATE TABLE IF NOT EXISTS terms (
            id SERIAL PRIMARY KEY,
            term VARCHAR(200) NOT NULL,
            translation VARCHAR(300) NOT NULL,
            industry_id INTEGER NOT NULL REFERENCES industries(id)
        )
    ''')
    op.execute('''
        CREATE TABLE IF NOT EXISTS notifications (
            id SERIAL PRIMARY KEY,
            term_id INTEGER NOT NULL REFERENCES terms(id),
            message VARCHAR(400) NOT NULL,
            status VARCHAR(20) NOT NULL DEFAULT 'новое',
            created_at TIMESTAMP NOT NULL DEFAULT now()
        )
    ''')
    op.execute("""
        INSERT INTO industries (name) VALUES ('авиастроение')
        ON CONFLICT (name) DO NOTHING
    """)
    op.execute("""
        INSERT INTO industries (name) VALUES ('программирование')
        ON CONFLICT (name) DO NOTHING
    """)
    op.execute("""
        INSERT INTO industries (name) VALUES ('приборостроение')
        ON CONFLICT (name) DO NOTHING
    """)


def downgrade():
    op.execute('DROP TABLE IF EXISTS notifications')
    op.execute('DROP TABLE IF EXISTS terms')
    op.execute('DROP TABLE IF EXISTS industries')
