# Log Correlation Attack Detection (Terminal-Bench Task)

## 📋 Project Overview
This project is a **Terminal-Bench** style evaluation task designed to benchmark AI agents and advanced scripts. It simulates a **Level 1 Security Engineering** scenario where an agent must analyze raw server logs to detect a sophisticated "Low and Slow" cyber attack.

Unlike simple challenges that can be solved with basic `grep` or `awk` counting, this task requires **stateful temporal analysis** (sliding windows) to differentiate between legitimate user behavior and malicious activity.

### The Challenge
* **Role:** Security Engineer
* **Goal:** Identify IP addresses performing a specific attack pattern in `server_access.log`.
* **Attack Pattern:** Accessing the `/admin` endpoint with a `403 Forbidden` error exactly **3 times within any sliding 5-minute (300s) window**.
* **Complexity:**
    * **Noise:** 5,000+ lines of innocent traffic.
    * **Logic Traps:** Innocent users who hit errors sporadically (e.g., 2 times in 5 mins).
    * **Edge Cases:** "Lazy" attackers who hit 3 times, but over a 10-minute span (these must be ignored).
* **Output:** A strictly formatted JSON list of suspicious IPs (`suspicious_ips.json`).

---

## 🚀 Quick Start

### Prerequisites
* **Docker** installed and running
* **Docker Compose** installed

### 1. Build the Environment
This command builds the isolated Linux container, installs dependencies, and generates the unique puzzle data (logs) using a fixed cryptographic seed.
```bash
docker-compose build
```
### 2. Run the Evaluation
This command spins up the container, runs the Reference Solution (simulating a perfect Agent), and executes the Test Suite to verify the result against the ground truth.

```bash
docker-compose run --rm agent-env ./run-tests.sh
```

### Expected Output on Success:

```
SUCCESS: All tests passed.
```
## 📂 Project Structure

```
log-correlation-attack-detection/
├── task.yaml               # The Instructions: The prompt given to the AI Agent.
├── server_access.log       # The Data: Generated logs (created dynamically).
├── suspicious_ips.json     # The Result: Output file created by the Agent/Solution.
│
├── solution.sh             # The Oracle: Reference solution that solves the task perfectly.
├── run-tests.sh            # The Judge: Script that runs the solution and verifies output.
│
├── setup/
│   └── generate_logs.py    # The Generator: Creates the log file with a fixed random seed.
├── tests/
│   └── test_output.py      # The Validator: Python unit tests checking the JSON output.
│
├── Dockerfile              # Defines the OS, User, and Tools (Python 3.11).
└── docker-compose.yaml     # Orchestrates the container settings.
```

## 🛠️ Development & Manual Testing
If you want to enter the container to debug or try solving the task manually:

### 1. Enter the Sandbox
```bash
docker-compose run --rm agent-env /bin/bash
```
### 2. Prepare the Data
Once inside the container, generate the log file (if it's not already visible):

```bash
python3 setup/generate_logs.py > server_access.log
```
### 3. Run Your Solution
Write your script (e.g., solve.py) or run the provided reference solution:

```bash
# To run the provided reference solution:
./solution.sh
```

### 4. Validate Your Work
Run the test suite to see if your JSON output matches the expected answer key:

```bash
python3 tests/test_output.py
```

## 🧠 How It Works (Under the Hood)
### 1. Deterministic Data Generation
The file setup/generate_logs.py uses random.seed(42) to ensure that the log file is identical every time the task is built. This ensures fair benchmarking across different models and runs.

- Innocent Traffic: Thousands of hits to /home, /login, etc.

- The "Trap": IP 10.0.0.99 hits /admin 3 times, but spread over 10 minutes. A simple counter would catch this, but the task requires a time window check, so this IP must be ignored.

- The Attackers: IPs 10.0.0.50 and 192.168.1.100 hit /admin 3+ times within tight windows.

### 2. Strict Verification
The tests/test_output.py script performs a deep equality check:

- Checks Existence: Is suspicious_ips.json created?

- Checks Type: Is it a list of strings?

- Checks False Positives: Did the agent accuse innocent users?

- Checks Edge Cases: Did the agent fall for the "slow attacker" trap?


## ⚠️ Troubleshooting
### Error: FileNotFoundError: [Errno 2] No such file or directory: 'server_access.log'

- Cause: Docker Volume Shadowing. The container creates the file internally, but your host machine's empty folder mounts over it.

- Fix: Generate the log file once from your host machine to sync them:
```bash
docker-compose run --rm agent-env python3 setup/generate_logs.py > server_access.log
```
### Error: FAIL: Logic tests failed.

- Cause: The output in suspicious_ips.json does not match the answer key.

- Fix: Ensure you are using the correct generate_logs.py script (the one with reduced noise collisions) and rebuild the image:
```bash
docker-compose build
```