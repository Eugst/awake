@echo off
REM Setup script for Awake - Windows

echo Setting up Awake environment...

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed. Please install Python 3.6 or higher.
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo Found Python %PYTHON_VERSION%

REM Remove old virtual environment if it exists
if exist venv (
    echo Virtual environment already exists. Removing old one...
    rmdir /s /q venv
)

REM Create virtual environment
echo Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip

REM Install requirements
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Setup complete!
echo.
echo To use Awake:
echo   1. Activate the virtual environment:
echo      venv\Scripts\activate.bat
echo   2. Run the script:
echo      python awake.py --help
echo.
echo To deactivate the virtual environment later:
echo      deactivate
