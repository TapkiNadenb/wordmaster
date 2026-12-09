"""Версия 0.0.6: пример использования у термина.

Новое необязательное поле example. У записей, созданных до обновления,
поле остаётся пустым (NULL) — на экранах показывается «—».
"""
from alembic import op

revision = '002_term_example'
down_revision = '001_initial'
branch_labels = None
depends_on = None


def upgrade():
    op.execute('ALTER TABLE terms ADD COLUMN IF NOT EXISTS example VARCHAR(500)')


def downgrade():
    op.execute('ALTER TABLE terms DROP COLUMN IF EXISTS example')
