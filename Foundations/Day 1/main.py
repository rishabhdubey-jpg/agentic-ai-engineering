# main.py
from utils import save_json, load_json

user = {"name": "Ravi", "skills": ["python", "ts"]}
save_json(user, "user.json")
print(load_json("user.json"))