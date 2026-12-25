from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from database import get_db

bp = Blueprint("auth", __name__)


@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        try:
            res = get_db().auth.sign_in_with_password({"email": email, "password": password})
            session["user"] = res.user.email
            session["user_id"] = res.user.id
            return redirect(url_for("home"))
        except Exception as e:
            flash(f"Login failed: {e}")

    return render_template("login.html")


@bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        try:
            get_db().auth.sign_up({"email": email, "password": password})
            flash("Account created. Please log in.")
            return redirect(url_for("auth.login"))
        except Exception as e:
            flash(f"Signup failed: {e}")

    return render_template("register.html")


@bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))