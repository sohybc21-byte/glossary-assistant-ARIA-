import os
from flask import Flask, render_template, request, jsonify, session
from search import lookup
from log_analyzer_core import check_logs
from auth import create_user, check_password
from datetime import datetime

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-change-later")

def log_attempt(username, success):
    status = "SUCCESS" if success else "FAILED"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"{timestamp} LOGIN {status} user={username} ip=127.0.0.1\n"
    with open("sample.log", "a", encoding="utf-8") as f:
        f.write(line)

@app.route("/")
def home():
    return render_template("index.html", logged_in=session.get("user") is not None)

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    success = check_password(data["username"], data["password"])
    log_attempt(data["username"], success)
    if success:
        session["user"] = data["username"]
        return jsonify({"ok": True})
    return jsonify({"ok": False})

@app.route("/signup", methods=["POST"])
def signup():
    data = request.json
    create_user(data["username"], data["password"])
    return jsonify({"ok": True})

@app.route("/ask", methods=["POST"])
def ask():
    if not session.get("user"):
        return jsonify({"error": "not logged in"}), 401
    question = request.json["question"]
    results = lookup(question)
    return jsonify({"results": results})

@app.route("/logs", methods=["GET"])
def logs():
    if not session.get("user"):
        return jsonify({"error": "not logged in"}), 401
    alerts = check_logs()
    return jsonify({"alerts": alerts})

if __name__ == "__main__":
    app.run()