# === Завдання 2 ===  (файл app.py)

from flask import Flask, jsonify, request
import json
import os

app = Flask(__name__)
DATA_FILE = "users.json"

if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump([], f)

def load_users():
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_users(users):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, ensure_ascii=False, indent=2)

@app.route("/users", methods=["GET"])
def get_users():
    users = load_users()
    return jsonify({"status": "success", "data": users, "message": ""})

@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()
    if not data or "name" not in data:
        return jsonify({"status": "error", "data": None, "message": "name is required"}), 400
    
    users = load_users()
    new_id = len(users) + 1
    user = {"id": new_id, **data}
    users.append(user)
    save_users(users)
    
    return jsonify({"status": "success", "data": user, "message": "user created"}), 201

@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    users = load_users()
    user = next((u for u in users if u["id"] == user_id), None)
    if user:
        return jsonify({"status": "success", "data": user, "message": ""})
    return jsonify({"status": "error", "data": None, "message": "user not found"}), 404

@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    data = request.get_json()
    users = load_users()
    for i, user in enumerate(users):
        if user["id"] == user_id:
            users[i].update(data)
            save_users(users)
            return jsonify({"status": "success", "data": users[i], "message": "user updated"})
    return jsonify({"status": "error", "data": None, "message": "user not found"}), 404

@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    users = load_users()
    users = [u for u in users if u["id"] != user_id]
    save_users(users)
    return jsonify({"status": "success", "data": None, "message": "user deleted"})

if __name__ == "__main__":
    app.run(debug=True, port=5000)