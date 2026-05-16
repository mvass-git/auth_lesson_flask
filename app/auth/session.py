from functools import wraps

from flask import flash, g, redirect, session, url_for

from app.repositories.users import get_user_by_id


def load_logged_in_user():
    # g.user - це "поточний користувач" на час одного запиту.
    user_id = session.get("user_id")
    g.user = get_user_by_id(user_id) if user_id else None


def login_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        # Це новий декоратор уроку: не для БД, а для контролю доступу до сторінок.
        # TODO: якщо у session немає user_id, показати flash і зробити redirect на auth.login
        return func(*args, **kwargs)

    return wrapper
