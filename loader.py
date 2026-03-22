import json
import os

def load_facts():
    # Get root project directory
    BASE_DIR = os.path.dirnameBASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    
    file_path = os.path.join(BASE_DIR, "data", "facts.json")

    with open(file_path, "r") as f:
        return json.load(f)