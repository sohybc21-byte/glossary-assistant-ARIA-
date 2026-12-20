import json
from auth import hash_password

COMMON_PASSWORDS = [
    "123456", "password", "qwerty", "letmein", "admin",
    "welcome", "monkey", "dragon", "football", "iloveyou",
    "abc123", "111111", "sunshine", "princess", "trustno1"
]

def crack(username):
    with open("users.json", encoding="utf-8") as f:
        users = json.load(f)
    if username not in users:
        print("No such user.")
        return
    salt = users[username]["salt"]
    target = users[username]["hash"]
    for guess in COMMON_PASSWORDS:
        _, hashed = hash_password(guess, salt)
        if hashed == target:
            print("Cracked! Password is:", guess)
            return
    print("Not found in common password list.")

if __name__ == "__main__":
    name = input("Username to crack: ")
    crack(name)