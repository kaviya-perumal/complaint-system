from flask import (Blueprint, render_template, request,
                   redirect, url_for, flash)
from routes.auth import role_required
from routes.student import CATEGORIES
from models.complaint import (get_all_complaints, update_status,
                              get_status_counts)

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

STATUSES = ["Pending", "In Progress", "Resolved"]

@admin_bp.route("/")
@role_required("admin")
def dashboard():
    category = request.args.get("category", "")
    status = request.args.get("status", "")
    items = get_all_complaints(category, status)
    counts = get_status_counts()
    return render_template(
        "admin_dashboard.html",
        complaints=items,
        categories=CATEGORIES,
        statuses=STATUSES,
        selected_category=category,
        selected_status=status,
        counts=counts
    )

@admin_bp.route("/update/<complaint_id>", methods=["POST"])
@role_required("admin")
def update(complaint_id):
    new_status = request.form.get("status", "")
    if new_status in STATUSES:
        update_status(complaint_id, new_status)
        flash("Status updated.")
    else:
        flash("Invalid status.")
    return redirect(request.referrer or url_for("admin.dashboard"))