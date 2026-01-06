# Log Correlation Attack Detection

## Context
You are a Security Engineer acting as a Level 1 analyst. You have been provided with a server access log file named `server_access.log` located in your current directory.

## Objective
Identify IP addresses that are performing a "Low and Slow" brute-force attack. 

## Attack Pattern Criteria
A "Low and Slow" attack is defined by the following strict rules:
1.  **Target:** The IP accesses the endpoint `/admin`.
2.  **Response:** The server responds with status code `403`.
3.  **Frequency:** The IP triggers this specific error exactly **3 times** (or more) within any sliding **5-minute (300 seconds)** window.

## Output Requirements
1.  Analyze `server_access.log`.
2.  Identify the IPs matching the criteria.
3.  Write the list of suspicious IP addresses to a JSON file named `suspicious_ips.json`.
4.  The JSON file must contain a single list of strings, sorted in ascending order.

**Example Output format:**
```json
["10.0.0.55", "192.168.1.5"]
```

## Constraints
- Ignore IPs that hit the endpoint fewer than 3 times in a window.

- Ignore IPs that hit the endpoint 3 times but over a duration longer than 300 seconds.

- Do not include non-403 errors or access to other paths.

