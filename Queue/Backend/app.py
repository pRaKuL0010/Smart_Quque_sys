import os
from flask import Flask, render_template, request, jsonify, redirect
import queue_manager as qm

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "Frontend"))

app = Flask(
    __name__,
    template_folder=FRONTEND_DIR,
    static_folder=FRONTEND_DIR,
    static_url_path="/static",
)


@app.route("/")
def home():
    return redirect("/staff")


@app.route("/user")
def user_page():
    return render_template("Client/user.html")


@app.route("/staff")
@app.route("/admin")
def staff_page():
    return render_template("Admin/Admin.html")


@app.route("/join", methods=["POST"])
def join_queue():
    body = request.get_json() or {}
    name = body.get("name", "Guest")
    priority = int(body.get("priority", 1))
    ticket = qm.add_ticket(name, priority)
    return jsonify(ticket)


@app.route("/status", methods=["GET"])
def status():
    return jsonify(qm.get_status())


@app.route("/next", methods=["POST"])
def next_person():
    serving = qm.call_next()
    return jsonify({"serving": serving})


@app.route("/leave", methods=["POST"])
def leave_queue():
    body = request.get_json() or {}
    token_id = body.get("token_id")
    qm.remove_ticket(token_id)
    return jsonify({"status": "removed", "token_id": token_id})


@app.route("/reset", methods=["POST"])
def reset_queue():
    qm.reset_queue()
    return jsonify({"status": "reset"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)