import json


def load_json(path):
    """
    Load JSON data from a file.
    """
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_json(path, data):
    """
    Save JSON data to a file.
    """
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)