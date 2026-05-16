from app.db import with_connection


@with_connection
def get_user_by_email(connection, cursor, email):
    # Аналогічно до CRUD-уроку: окрема функція для окремого SQL-запиту.
    cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
    return cursor.fetchone()


@with_connection
def get_user_by_id(connection, cursor, user_id):
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    return cursor.fetchone()


@with_connection
def create_user(connection, cursor, full_name, email, password_hash, age, track, newsletter):
    # Тут структура знайома з CRUD: INSERT-запит, але для таблиці users.
    # TODO: вставити нового користувача в таблицю users разом з created_at
    connection.commit()
