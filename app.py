import os
from flask import Flask, redirect, url_for, session
from dotenv import load_dotenv
from routes.auth import auth_bp
from routes.student import student_bp
from routes.admin import admin_bp

load_dotenv()
app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dev-secret-change-me")

app.register_blueprint(auth_bp)
app.register_blueprint(student_bp)
app.register_blueprint(admin_bp)

@app.route("/")
def index():
    role = session.get("role")
    if role == "admin":
        return redirect(url_for("admin.dashboard"))
    if role == "student":
        return redirect(url_for("student.home"))
    return redirect(url_for("auth.login"))

if __name__ == "__main__":
    app.run(debug=False)