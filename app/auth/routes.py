from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from app.repositories.users import create_user, get_user_by_email


# auth_bp - це група маршрутів, які стосуються автентифікації користувача.
auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        # Як і в CRUD-уроці, спочатку дістаємо дані з HTML-форми через request.form.
        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        age = request.form.get("age", "0").strip()
        track = request.form.get("track", "").strip()
        newsletter = 1 if request.form.get("newsletter") == "yes" else 0

        # TODO: перевірити, що обов'язкові поля не порожні
        # TODO: перевірити, що користувача з таким email ще немає
        # Нове відносно CRUD: замість збереження plain-text пароля створюємо його хеш.
        password_hash = generate_password_hash(password)
        # TODO: викликати create_user(...)
        # TODO: показати flash про успішну реєстрацію і перенаправити на auth.login

    return render_template("register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        # Як і раніше, читаємо запис з БД. Але тепер шукаємо не product, а user.
        user = get_user_by_email(email)

        # TODO: якщо user не знайдений або пароль неправильний, показати flash з помилкою
        # Нове відносно CRUD: перевіряємо пароль через check_password_hash(...), а не через ==.
        # TODO: якщо все добре, очистити session
        # session зберігає ознаку того, що користувач уже увійшов у систему.
        # TODO: записати session["user_id"] = user["id"]
        # TODO: перенаправити на main.profile

    return render_template("login.html")


@auth_bp.route("/logout", methods=["POST"])
def logout():
    # Logout - це завершення сесії: прибираємо user_id і користувач знову стає гостем.
    # TODO: очистити session, показати flash і повернути користувача на main.home
    return redirect(url_for("main.home"))
