from flask import (Blueprint, render_template, request,
                   redirect, url_for, session, flash)
from routes.auth import role_required
from models.complaint import create_complaint, get_complaints_by_user

student_bp = Blueprint("student", __name__, url_prefix="/student")

CATEGORIES = ["Academic", "Hostel", "Transport", "Canteen",
              "Infrastructure", "Library", "Other"]

@student_bp.route("/")
@role_required("student")
def home():
    return redirect(url_for("student.my_complaints"))

@student_bp.route("/submit", methods=["GET", "POST"])
@role_required("student")
def submit():
    if request.method == "POST":
        category = request.form["category"]
        description = request.form["description"].strip()
        if category not in CATEGORIES:
            flash("Please choose a valid category.")
        elif len(description) < 10:
            flash("Description must be at least 10 characters.")
        else:
            create_complaint(session["user_id"], session["name"],
                             category, description)
            flash("Complaint submitted successfully!")
            return redirect(url_for("student.my_complaints"))
    return render_template("submit.html", categories=CATEGORIES)

@student_bp.route("/my-complaints")
@role_required("student")
def my_complaints():
    items = get_complaints_by_user(session["user_id"])
    return render_template("my_complaints.html", complaints=items)

@student_bp.route("/report")
@role_required("student")
def report():
    items = list(get_complaints_by_user(session["user_id"]))
    return render_template("report.html", complaints=items)

@student_bp.route("/download")
@role_required("student")
def download():
    import csv, io
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(["Category", "Description", "Status"])
    for c in get_complaints_by_user(session["user_id"]):
        writer.writerow([c.get("category"), c.get("description"), c.get("status")])
    return out.getvalue(), 200, {
        "Content-Type": "text/csv",
        "Content-Disposition": "attachment; filename=my_complaints.csv"
    }