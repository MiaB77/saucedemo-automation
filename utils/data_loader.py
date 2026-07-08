import json
import os


def load_login_data():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    file_path = os.path.join(base_dir, "data", "login_data.json")

    with open(file_path, "r") as f:
        return json.load(f)