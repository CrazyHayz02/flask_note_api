from flask import Blueprint, flash, render_template, redirect, url_for, request
from flask_login import login_user, logout_user
from .models import User
from .extensions import db

auth = Blueprint("auth", __name__, template_folder="../templates")

@auth.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        # ✅ Correct duplicate check
        existing_user = User.query.filter_by(username=username).first()
        if existing_user:
            flash("Username already exists. Please choose another.", "error")
            return render_template("register.html")

        # ✅ Create user only after validation
        user = User(username=username)
        user.set_password(password)

        db.session.add(user)
        db.session.commit()

        flash("Registration successful. Please log in.", "success")
        return redirect(url_for("auth.login"))

    return render_template("register.html")

@auth.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = User.query.filter_by(
            username=request.form["username"]
        ).first()

        if user and user.check_password(request.form["password"]):
            login_user(user)
            flash("Logged in successfully.", "success")
            return redirect(url_for("main.notes"))

        # ❌ Login failed
        flash("Invalid username or password.", "error")

    return render_template("login.html")

@auth.route("/logout")
def logout():
    logout_user()
    return redirect(url_for("auth.login"))
