from .articles_table import articles_table

MIGRATIONS = [articles_table]


def run_migrations(conn):
    for sql in MIGRATIONS:
        conn.execute(sql)
    conn.commit()
