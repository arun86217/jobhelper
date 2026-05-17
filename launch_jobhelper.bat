:: filename: Desktop\launch_jobhelper.bat

@echo off

title Resume Intelligence Platform Launcher

echo ==========================================
echo Starting Resume Intelligence Platform
echo ==========================================

REM CHANGE THIS PATH IF YOUR PROJECT LOCATION CHANGES
set PROJECT_DIR=J:\jobhelper

cd /d %PROJECT_DIR%

echo.
echo Activating virtual environment...
call venv\Scripts\activate

echo.
echo Starting Backend Server...
start "Backend API" cmd /k "cd /d %PROJECT_DIR%\backend && call ..\venv\Scripts\activate.bat && uvicorn main:app --reload"

timeout /t 5 >nul

echo.
echo Starting Frontend Streamlit App...
start "Frontend UI" cmd /k "cd /d %PROJECT_DIR% && call venv\Scripts\activate && streamlit run frontend\app.py"

timeout /t 3 >nul

echo.
echo Opening browser...
start http://localhost:8501

echo.
echo ==========================================
echo Backend  : http://localhost:8000
echo Frontend : http://localhost:8501
echo ==========================================

pause
