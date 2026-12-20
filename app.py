from flask import Flask, render_template, request, jsonify, session
from search import lookup
from auth import create_user, check_password

app = Flask(__name__)
app.secret_key = "dev-secret-change-later"

@app.route("/")
def home():
    return render_template("index.html", logged_in=session.get("user") is not None)

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    if check_password(data["username"], data["password"]):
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

if __name__ == "__main__":
    app.run(debug=True)