# storage.py

import json
from student import Student

DATA_FILE = "data/students.json"

def load_students():
    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
            return [Student.from_dict(d) for d in data]
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_students(students):
    with open(DATA_FILE, "w") as f:
        json.dump([s.to_dict() for s in students], f, indent=4)
