import json, os, hashlib, hmac

USERS_FILE = "users.json"

def load_users():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, encoding="utf-8") as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=2)

def hash_password(password, salt=None):
    if salt is None:
        salt = os.urandom(16).hex()
    dk = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), 100000)
    return salt, dk.hex()

def create_user(username, password):
    users = load_users()
    salt, hashed = hash_password(password)
    users[username] = {"salt": salt, "hash": hashed}
    save_users(users)
    print("User created:", username)

def check_password(username, password):
    users = load_users()
    if username not in users:
        return False
    salt = users[username]["salt"]
    _, hashed = hash_password(password, salt)
    return hmac.compare_digest(hashed, users[username]["hash"])

if __name__ == "__main__":
    action = input("Type 'new' to create a user or 'check' to test login: ")
    u = input("Username: ")
    p = input("Password: ")
    if action == "new":
        create_user(u, p)
    else:
        print("Match!" if check_password(u, p) else "No match.")