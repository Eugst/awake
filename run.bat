@echo off
REM Convenience script to run Awake with the virtual environment

REM Check if virtual environment exists
if not exist venv (
    echo Virtual environment not found. Running setup first...
    call setup.bat
)

REM Activate virtual environment and run awake
call venv\Scripts\activate.bat
python awake.py %*
