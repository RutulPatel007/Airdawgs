#!/bin/bash

# Create the python solution script
cat << 'EOF' > solve_script.py
import json
from collections import defaultdict

LOG_FILE = "server_access.log"
WINDOW_SIZE = 300
THRESHOLD = 3
TARGET_PATH = "/admin"
TARGET_STATUS = "403"

hits = defaultdict(list)

# Parse Log
try:
    with open(LOG_FILE, 'r') as f:
        for line in f:
            parts = [p.strip() for p in line.split("|")]
            if len(parts) < 5: continue
            ts, ip, method, path, status, _ = parts
            if path == TARGET_PATH and status == TARGET_STATUS:
                hits[ip].append(int(ts))
except FileNotFoundError:
    print("Error: Log file not found")
    exit(1)

suspicious = []

# Logic: Sliding Window
for ip, timestamps in hits.items():
    timestamps.sort()
    for i in range(len(timestamps)):
        if i + (THRESHOLD - 1) < len(timestamps):
            start_time = timestamps[i]
            end_time = timestamps[i + (THRESHOLD - 1)]
            if end_time - start_time <= WINDOW_SIZE:
                suspicious.append(ip)
                break

suspicious.sort()

with open("suspicious_ips.json", "w") as f:
    json.dump(suspicious, f)
EOF

# Run it
python3 solve_script.py
rm solve_script.py