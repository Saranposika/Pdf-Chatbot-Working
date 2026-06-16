@echo off
REM PDF RAG Chatbot Quick Start Script for Windows

echo 🚀 PDF RAG Chatbot - Quick Start
echo ==================================

REM Check if .env exists
if not exist .env (
    echo Creating .env from template...
    copy .env.example .env
    echo Created .env - please edit with your API keys
    echo.
)

REM Check if venv exists
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate venv
call venv\Scripts\activate.bat

REM Install requirements
echo Installing Python dependencies...
pip install -r backend/requirements.txt

echo.
echo Backend setup complete!
echo Starting backend on http://localhost:5000
echo.
echo Make sure Ollama is running: ollama serve
echo.

REM Start the backend
python backend/app.py
