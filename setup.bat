@echo off
REM Quick Start Script for DocuQuery (Windows)

echo.
echo ======================================
echo 🚀 DocuQuery Setup and Run (Windows)
echo ======================================
echo.

REM Check Python version
python --version

REM Create virtual environment
echo.
echo 📦 Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo ✅ Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo 📥 Installing dependencies...
pip install -r requirements.txt

REM Create .env file if it doesn't exist
if not exist .env (
    echo 📝 Creating .env file...
    copy .env.example .env
    echo ⚠️  Please edit .env and add your OPENAI_API_KEY
    pause
)

echo.
echo ======================================
echo ✅ Setup Complete!
echo ======================================
echo.
echo To run the application:
echo.
echo Terminal 1 (Backend):
echo   uvicorn main:app --reload --host 0.0.0.0 --port 8000
echo.
echo Terminal 2 (Frontend):
echo   streamlit run app.py
echo.
echo Then open:
echo   Backend API: http://localhost:8000/docs
echo   Frontend: http://localhost:8501
echo.
pause
