@echo off
echo 🎓 Educational AI Agent Launcher
echo ================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.7+ from https://python.org
    pause
    exit /b 1
)

REM Check if requirements are installed
echo 📦 Checking dependencies...
pip show openai >nul 2>&1
if errorlevel 1 (
    echo 📥 Installing required dependencies...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ Failed to install dependencies
        pause
        exit /b 1
    )
)

REM Check for API key
if "%OPENAI_API_KEY%"=="" (
    if not exist .env (
        echo ⚠️  Warning: No OpenAI API key found!
        echo.
        echo Please either:
        echo 1. Set environment variable: set OPENAI_API_KEY=your_key_here
        echo 2. Create a .env file with: OPENAI_API_KEY=your_key_here
        echo.
        echo Get your API key from: https://platform.openai.com/api-keys
        echo.
        pause
    )
)

echo 🚀 Starting Educational AI Agent...
echo.
python explanation.py

echo.
echo 👋 Thanks for using Educational AI Agent!
pause
