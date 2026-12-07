import json
import os
from models import create_ticket

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "queue_data.json")
AVG_SERVICE_MINS = 2


def load_data():
    if not os.path.exists(DATA_FILE):
        return {"counter": 0, "serving": None, "queue": []}
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)


def _recalculate(data):
    data["queue"].sort(key=lambda t: (-t["priority"], t["joined_at"]))
    for index, ticket in enumerate(data["queue"]):
        ticket["eta_minutes"] = (index + 1) * AVG_SERVICE_MINS


def add_ticket(name, priority):
    data = load_data()
    data["counter"] += 1
    ticket = create_ticket(data["counter"], name, priority, AVG_SERVICE_MINS)
    data["queue"].append(ticket)
    _recalculate(data)
    save_data(data)
    return ticket


def get_status():
    data = load_data()
    return {
        "serving": data["serving"],
        "queue": data["queue"],
    }


def call_next():
    data = load_data()
    if data["queue"]:
        data["serving"] = data["queue"].pop(0)
        _recalculate(data)
    else:
        data["serving"] = None
    save_data(data)
    return data["serving"]


def remove_ticket(token_id):
    data = load_data()
    data["queue"] = [t for t in data["queue"] if t["token_id"] != token_id]
    _recalculate(data)
    save_data(data)
    return token_id


def reset_queue():
    save_data({"counter": 0, "serving": None, "queue": []})