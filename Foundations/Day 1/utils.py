# Create utils.py containing save_json(data, path) and load_json(path). In main.py, import them, save a dict like {"name": "Ravi", "skills": ["python", "ts"]} to user.json, load it back, and print it.

# utils.py
import json

def save_json(data, path):
    with open(path, "w") as f:
        json.dump(data, f, indent=2)

def load_json(path):
    with open(path) as f:
        return json.load(f)