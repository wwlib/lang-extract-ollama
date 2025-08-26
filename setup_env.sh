#!/bin/bash
# Script to set up Python virtual environment for lang-extract-ollama

echo "Setting up Python virtual environment..."

# Make sure we're using the correct Python version
PYTHON_CMD="/opt/homebrew/bin/python3.11"

# Check if Python 3.11 is available
if ! command -v "$PYTHON_CMD" &> /dev/null; then
    echo "Error: Python 3.11 not found. Please install it with: brew install python@3.11"
    exit 1
fi

# Remove existing virtual environment if it exists
if [ -d ".venv" ]; then
    echo "Removing existing virtual environment..."
    rm -rf .venv
fi

# Create new virtual environment
echo "Creating virtual environment with Python 3.11..."
$PYTHON_CMD -m venv .venv

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "Installing requirements..."
pip install -r requirements.txt

echo "Virtual environment setup complete!"
echo "To activate the environment in the future, run: source .venv/bin/activate"
echo "Python version: $(python --version)"
