from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from db import db

users = db["users"]
users.create_index("email", unique=True)

def create_user(name, email, password, role="student"):
    return users.insert_one({
        "name": name,
        "email": email.lower(),
        "password": generate_password_hash(password),
        "role": role,
        "created_at": datetime.utcnow()
    })

def find_by_email(email):
    return users.find_one({"email": email.lower()})

def verify_password(user, password):
    return check_password_hash(user["password"], password)