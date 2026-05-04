@echo off
REM Installation Script for Windows Command Prompt
REM Run this script to set up the backend

echo === Adaptive Viva Examiner - Backend Installation ===
echo.

REM Check Python version
echo Checking Python version...
python --version
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH!
    echo Please install Python 3.9+ from https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Create virtual environment
echo.
echo Creating virtual environment...
if exist venv (
    echo Removing existing venv...
    rmdir /s /q venv
)
python -m venv venv

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo.
echo Upgrading pip, setuptools, and wheel...
python -m pip install --upgrade pip setuptools wheel

REM Install dependencies
echo.
echo Installing dependencies...
echo This may take a few minutes...

echo.
echo [1/5] Installing web framework...
pip install fastapi==0.104.1 uvicorn[standard]==0.24.0 python-multipart==0.0.6

echo [2/5] Installing data validation...
pip install pydantic==2.5.0 pydantic-settings==2.1.0

echo [3/5] Installing utilities...
pip install python-dotenv==1.0.0 httpx==0.25.1 requests==2.31.0

echo [4/5] Installing testing tools...
pip install pytest==7.4.3 pytest-asyncio==0.21.1

echo [5/5] Installing IBM services...
pip install ibm-watson-machine-learning ibm-cloud-sdk-core cloudant

REM Verify installation
echo.
echo Verifying installation...
pip show fastapi >nul 2>&1
if errorlevel 1 (
    echo X fastapi NOT installed
) else (
    echo √ fastapi installed
)

pip show uvicorn >nul 2>&1
if errorlevel 1 (
    echo X uvicorn NOT installed
) else (
    echo √ uvicorn installed
)

pip show pydantic >nul 2>&1
if errorlevel 1 (
    echo X pydantic NOT installed
) else (
    echo √ pydantic installed
)

pip show ibm-watson-machine-learning >nul 2>&1
if errorlevel 1 (
    echo X ibm-watson-machine-learning NOT installed
) else (
    echo √ ibm-watson-machine-learning installed
)

echo.
echo === Installation Complete! ===
echo.
echo Next steps:
echo 1. Update .env file with your IBM credentials
echo 2. Run: python main.py
echo 3. Access API at: http://localhost:8000
echo.
pause

@REM Made with Bob
