#!/bin/bash

# 0. Ensure environment is ready (Fix for Volume Shadowing)
if [ ! -f "server_access.log" ]; then
    echo "Generating server_access.log..."
    python3 setup/generate_logs.py > server_access.log
fi

# 1. Ensure clean state
rm -f suspicious_ips.json

# 2. Run the solution (simulating the Agent)
# In a real benchmark, the agent runs independently. 
# Here we run the solution script explicitly to test it.
./solution.sh

# 3. Verify output existence
if [ ! -f "suspicious_ips.json" ]; then
    echo "FAIL: suspicious_ips.json not found."
    exit 1
fi

# 4. Run Python verification tests
python3 tests/test_output.py
EXIT_CODE=$?

if [ $EXIT_CODE -eq 0 ]; then
    echo "SUCCESS: All tests passed."
else
    echo "FAIL: Logic tests failed."
fi

exit $EXIT_CODE