from functools import wraps
import sqlite3

from flask import current_app


def get_connection():
    connection = sqlite3.connect(current_app.config["DATABASE_PATH"])
    connection.row_factory = sqlite3.Row
    return connection


def with_connection(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        with get_connection() as connection:
            cursor = connection.cursor()
            return func(connection, cursor, *args, **kwargs)

    return wrapper


@with_connection
def init_db(connection, cursor):
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            age INTEGER NOT NULL,
            track TEXT NOT NULL,
            newsletter INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL
        )
        """
    )
    connection.commit()
