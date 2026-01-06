FROM python:3.11-slim-bookworm

WORKDIR /app

# Install dependencies (pandas/pytest available if agent needs them)
RUN pip install --no-cache-dir pandas pytest

# Create a non-root user
RUN useradd -m agentuser

# Copy generator and create the log file in the image
COPY generate_logs.py /usr/local/bin/generate_logs.py
RUN python3 /usr/local/bin/generate_logs.py > /app/server_access.log

# Ensure permissions
RUN chown agentuser:agentuser /app/server_access.log

USER agentuser