# Python Environment Setup Guide

This project has been configured to use **regular Python virtual environments** instead of conda.

## Requirements

- Python 3.10 or higher (due to `langextract` package requirements)
- The project uses Python 3.11.13 installed via Homebrew

## Quick Setup

### Option 1: Automated Setup (Recommended)
```bash
./setup_env.sh
```

### Option 2: Manual Setup
```bash
# Remove any existing virtual environment
rm -rf .venv

# Create virtual environment with Python 3.11
/opt/homebrew/bin/python3.11 -m venv .venv

# Activate virtual environment
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Daily Usage

### Activate the environment
```bash
source .venv/bin/activate
```

### Run the application
```bash
# After activating the virtual environment
python app.py
```

### Deactivate the environment
```bash
deactivate
```

## Troubleshooting

### If you see "langextract requires Python >=3.10" error:
1. Make sure you're using Python 3.11: `/opt/homebrew/bin/python3.11 --version`
2. Recreate the virtual environment using the setup script
3. If Python 3.11 is not installed: `brew install python@3.11`

### If packages fail to install:
1. Activate the virtual environment: `source .venv/bin/activate`
2. Upgrade pip: `pip install --upgrade pip`
3. Try installing again: `pip install -r requirements.txt`

## Project Dependencies

- `langextract`: Language extraction functionality (requires Python >=3.10)
- `fastapi`: Web framework
- `uvicorn`: ASGI server
- `jinja2`: Template engine
- `python-multipart`: Form data handling

## Python Version Info

- **System Python**: 3.9.6 (not compatible with langextract)
- **Homebrew Python**: 3.11.13 (recommended for this project)
- **Virtual Environment**: Uses Python 3.11.13
