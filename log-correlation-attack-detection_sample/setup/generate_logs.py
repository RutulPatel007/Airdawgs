import random
import time

# Seed for absolute determinism
random.seed(42)

START_TIME = 1709230000
DURATION = 3600  # 1 hour of logs
LOG_FILE = "server_access.log"

# Target IPs (The correct answers)
GUILTY_IPS = ["10.0.0.50", "192.168.1.100"]

# Innocent IPs (Noise)
INNOCENT_IPS = [f"10.0.0.{i}" for i in range(1, 20)]

def generate_line(timestamp, ip, path, status):
    return f"{timestamp} | {ip} | GET | {path} | {status} | Mozilla/5.0"

logs = []

# 1. Generate background noise (innocent traffic)
for _ in range(5000):
    ts = START_TIME + random.randint(0, DURATION)
    ip = random.choice(INNOCENT_IPS)
    
    # FIX: Heavily weight traffic towards safe pages. 
    # Only 1% chance of hitting /admin for innocent users.
    path = random.choices(
        ["/home", "/login", "/about", "/admin"], 
        weights=[33, 33, 33, 1],
        k=1
    )[0]
    
    status = 200 if path != "/admin" else 403
    logs.append((ts, generate_line(ts, ip, path, status)))

# 2. Inject Attack Patterns (Guilty IPs)
# Guilty IP 1: 3 hits in 200 seconds (should be caught)
base_ts = START_TIME + 500
logs.append((base_ts, generate_line(base_ts, GUILTY_IPS[0], "/admin", 403)))
logs.append((base_ts + 100, generate_line(base_ts + 100, GUILTY_IPS[0], "/admin", 403)))
logs.append((base_ts + 200, generate_line(base_ts + 200, GUILTY_IPS[0], "/admin", 403)))

# Guilty IP 2: 4 hits in 60 seconds (should be caught)
base_ts = START_TIME + 1500
for i in range(4):
    logs.append((base_ts + (i*10), generate_line(base_ts + (i*10), GUILTY_IPS[1], "/admin", 403)))

# Edge Case: Innocent IP hits /admin 3 times but spread over 10 minutes (should NOT be caught)
base_ts = START_TIME + 2000
logs.append((base_ts, generate_line(base_ts, "10.0.0.99", "/admin", 403)))
logs.append((base_ts + 200, generate_line(base_ts + 200, "10.0.0.99", "/admin", 403)))
logs.append((base_ts + 400, generate_line(base_ts + 400, "10.0.0.99", "/admin", 403))) # Total spread 400s > 300s window

# Sort logs by timestamp
logs.sort(key=lambda x: x[0])

# Output
for _, line in logs:
    print(line)