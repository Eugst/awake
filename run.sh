#!/bin/bash
# Convenience script to run Awake with the virtual environment

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Virtual environment not found. Running setup first..."
    ./setup.sh
fi

# Activate virtual environment and run awake
source venv/bin/activate
python awake.py "$@"
