# Use a slim, secure base image
FROM python:3.11-slim-bookworm

# Set working directory
WORKDIR /app

# Install basic tools (no root privileges needed for the task itself)
# We include numpy/pandas just in case the agent wants to use them, 
# though standard library is sufficient.
RUN pip install --no-cache-dir pandas==2.2.0 pytest==8.0.0

# Copy task files
COPY setup/ /app/setup/
COPY tests/ /app/tests/

# Generate the data (Deterministic generation ensures every run is identical)
RUN python3 /app/setup/generate_logs.py > /app/server_access.log

# Clean up setup scripts to prevent the agent from reverse-engineering the generator
RUN rm -rf /app/setup

# Set non-root user for security (Standard Terminal-Bench practice)
RUN useradd -m agentuser
USER agentuser