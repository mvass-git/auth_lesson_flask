from flask import Blueprint, g, render_template

from app.auth.session import login_required


# main_bp - це група звичайних сторінок застосунку.
main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def home():
    return render_template("home.html")


@main_bp.route("/profile")
@login_required
def profile():
    return render_template("profile.html", user=g.user)
