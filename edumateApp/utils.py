import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
JSON_FILE = os.path.join(BASE_DIR, "users.json")

def load_users():
    """Load users from JSON safely."""
    try:
        with open(JSON_FILE, "r") as f:
            users = json.load(f)
        return users
    except Exception as e:
        print("Error loading users:", e)
        return []

def save_users(users):
    """Save users to JSON safely."""
    try:
        with open(JSON_FILE, "w") as f:
            json.dump(users, f, indent=4)
        return True
    except Exception as e:
        print("Error saving users:", e)
        return False
