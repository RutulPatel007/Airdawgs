#!/bin/bash

# Create the solution python script
cat << 'EOF' > solve.py
import json
from collections import defaultdict

LOG_FILE = "server_access.log"
WINDOW_SIZE = 300
THRESHOLD = 3
TARGET_PATH = "/admin"
TARGET_STATUS = "403"

# Dictionary to store timestamps of 403 hits per IP
hits = defaultdict(list)

with open(LOG_FILE, 'r') as f:
    for line in f:
        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 5:
            continue
            
        ts, ip, method, path, status, _ = parts
        
        if path == TARGET_PATH and status == TARGET_STATUS:
            hits[ip].append(int(ts))

suspicious = []

for ip, timestamps in hits.items():
    timestamps.sort()
    # Sliding window check
    for i in range(len(timestamps)):
        # Look ahead for the (THRESHOLD-1)th element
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

# Run the script
python3 solve.py