#!/usr/bin/env bash
# CareerLens AI Server Startup Script

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    ./venv/bin/pip install --upgrade pip
    ./venv/bin/pip install -r requirements.txt
fi

echo "=========================================================="
echo " Starting CareerLens AI Screening Platform..."
echo " Open your browser at: http://127.0.0.1:8000"
echo "=========================================================="

./venv/bin/uvicorn backend.app:app --host 0.0.0.0 --port 8000 --reload
