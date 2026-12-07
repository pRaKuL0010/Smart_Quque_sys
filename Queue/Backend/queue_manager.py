import json
import os
from datetime import datetime
from models import create_ticket

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "queue_data.json")
AVG_SERVICE_MINS = 2


def load_data():
    if not os.path.exists(DATA_FILE):
        return {"counter": 0, "serving": None, "queue": [], "history": []}
    with open(DATA_FILE, "r") as f:
        data = json.load(f)
    data.setdefault("history", [])
    return data


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)


def _format_wait(joined_iso, end_dt):
    joined_dt = datetime.fromisoformat(joined_iso)
    total_sec = max(0, int((end_dt - joined_dt).total_seconds()))
    mins, secs = divmod(total_sec, 60)
    return f"{mins}m {secs}s" if mins > 0 else f"{secs}s"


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
        "history": data["history"],
    }


def call_next():
    data = load_data()
    now = datetime.now()

    # Move the person currently being served into today's history
    if data["serving"]:
        finished = data["serving"]
        finished["status"] = "Served"
        finished["completed_display"] = now.strftime("%I:%M %p")
        data["history"].insert(0, finished)

    # Call the next person and lock in their wait time
    if data["queue"]:
        next_ticket = data["queue"].pop(0)
        next_ticket["wait_display"] = _format_wait(next_ticket["joined_at"], now)
        data["serving"] = next_ticket
        _recalculate(data)
    else:
        data["serving"] = None

    save_data(data)
    return data["serving"]


def remove_ticket(token_id):
    data = load_data()
    now = datetime.now()
    remaining = []

    for t in data["queue"]:
        if t["token_id"] == token_id:
            t["status"] = "Left"
            t["wait_display"] = _format_wait(t["joined_at"], now)
            t["completed_display"] = now.strftime("%I:%M %p")
            data["history"].insert(0, t)
        else:
            remaining.append(t)

    data["queue"] = remaining
    _recalculate(data)
    save_data(data)
    return token_id


def reset_queue():
    save_data({"counter": 0, "serving": None, "queue": [], "history": []})