#!/usr/bin/env bash

set -e

ROOT_DIR="log-correlation-attack-detection"

echo "Creating project structure: $ROOT_DIR"

# Create root directory
mkdir -p "$ROOT_DIR"

# Create files at root
touch "$ROOT_DIR/docker-compose.yaml"
touch "$ROOT_DIR/Dockerfile"
touch "$ROOT_DIR/run-tests.sh"
touch "$ROOT_DIR/solution.sh"
touch "$ROOT_DIR/task.yaml"

# Create setup directory and file
mkdir -p "$ROOT_DIR/setup"
touch "$ROOT_DIR/setup/generate_logs.py"

# Create tests directory and file
mkdir -p "$ROOT_DIR/tests"
touch "$ROOT_DIR/tests/test_output.py"

# Make shell scripts executable
chmod +x "$ROOT_DIR/run-tests.sh"
chmod +x "$ROOT_DIR/solution.sh"

echo "✅ Project structure created successfully!"
