from functools import wraps
from flask import (Blueprint, render_template, request,
                   redirect, url_for, session, flash)
from models.user import create_user, find_by_email, verify_password

auth_bp = Blueprint("auth", __name__)

def role_required(role):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            if session.get("role") != role:
                flash("Please log in with the right account.")
                return redirect(url_for("auth.login"))
            return f(*args, **kwargs)
        return wrapper
    return decorator

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"].strip()
        email = request.form["email"].strip().lower()
        password = request.form["password"]
        if len(password) < 6:
            flash("Password must be at least 6 characters.")
        elif find_by_email(email):
            flash("Email already registered.")
        else:
            create_user(name, email, password)
            flash("Registered! Please log in.")
            return redirect(url_for("auth.login"))
    return render_template("register.html")

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = find_by_email(request.form["email"].strip())
        if user and verify_password(user, request.form["password"]):
            session.clear()
            session["user_id"] = str(user["_id"])
            session["name"] = user["name"]
            session["role"] = user["role"]
            return redirect(url_for("index"))
        if user:
            return render_template("login.html", password_error=True)
        return render_template("login.html", email_error=True)
    return render_template("login.html")
@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))
@auth_bp.route("/forgot-password")
def forgot_password():
    return "Please contact the college admin to reset your password."