import re
from collections import defaultdict

THRESHOLD = 4

def check_logs(path="sample.log"):
    pattern = re.compile(r"(\S+ \S+) LOGIN (SUCCESS|FAILED) user=(\S+) ip=(\S+)")
    failed_counts = defaultdict(int)
    failed_users = defaultdict(set)

    with open(path, encoding="utf-8") as f:
        for line in f:
            m = pattern.match(line.strip())
            if not m:
                continue
            timestamp, result, user, ip = m.groups()
            if result == "FAILED":
                failed_counts[ip] += 1
                failed_users[ip].add(user)

    alerts = []
    for ip, count in failed_counts.items():
        if count >= THRESHOLD:
            alerts.append(f"{ip} had {count} failed logins (targeting: {', '.join(failed_users[ip])})")
    return alerts