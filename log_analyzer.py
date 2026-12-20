import re
from collections import defaultdict

THRESHOLD = 4

pattern = re.compile(r"(\S+ \S+) LOGIN (SUCCESS|FAILED) user=(\S+) ip=(\S+)")

failed_counts = defaultdict(int)
failed_users = defaultdict(set)

with open("sample.log", encoding="utf-8") as f:
    for line in f:
        m = pattern.match(line.strip())
        if not m:
            continue
        timestamp, result, user, ip = m.groups()
        if result == "FAILED":
            failed_counts[ip] += 1
            failed_users[ip].add(user)

print("=== Brute-force check ===")
flagged = False
for ip, count in failed_counts.items():
    if count >= THRESHOLD:
        flagged = True
        print(f"ALERT: {ip} had {count} failed logins (targeting: {', '.join(failed_users[ip])})")

if not flagged:
    print("No brute-force patterns detected.")