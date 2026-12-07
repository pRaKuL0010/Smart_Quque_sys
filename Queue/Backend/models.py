from datetime import datetime


def create_ticket(counter, name, priority, avg_service_mins=2):
    now = datetime.now()
    prefix = "P" if priority > 1 else "A"
    return {
        "token_id": f"{prefix}-{counter:02d}",
        "name": name.strip() or "Guest",
        "priority": priority,
        "joined_at": now.isoformat(),
        "arrival_display": now.strftime("%I:%M %p"),
        "eta_minutes": avg_service_mins,
    }