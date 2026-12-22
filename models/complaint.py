from datetime import datetime
from bson import ObjectId
from db import db

complaints = db["complaints"]

def create_complaint(user_id, name, category, description):
    return complaints.insert_one({
        "user_id": user_id,
        "student_name": name,
        "category": category,
        "description": description,
        "status": "Pending",
        "created_at": datetime.utcnow()
    })

def get_complaints_by_user(user_id):
    return list(complaints.find({"user_id": user_id}).sort("created_at", -1))

def get_all_complaints(category=None, status=None):
    query = {}
    if category:
        query["category"] = category
    if status:
        query["status"] = status
    return list(complaints.find(query).sort("created_at", -1))

def update_status(complaint_id, new_status):
    complaints.update_one(
        {"_id": ObjectId(complaint_id)},
        {"$set": {"status": new_status}}
    )

def get_status_counts():
    counts = {"Total": complaints.count_documents({})}
    for s in ["Pending", "In Progress", "Resolved"]:
        counts[s] = complaints.count_documents({"status": s})
    return counts