@echo off
setlocal
cd /d "%~dp0"

echo ============================================================================
echo   AI Dataset ^& Model Training Management System - University DBMS Portal
echo ============================================================================

where python >nul 2>nul
if %ERRORLEVEL% neq 0 (
    echo [ERROR] Python is not installed or not on PATH. Please install Python 3.10+.
    pause
    exit /b 1
)

if not exist ".env" (
    if exist ".env.example" (
        copy /Y ".env.example" ".env" >nul
        echo [NOTICE] Created .env from .env.example.
        echo          Please edit .env and set DB_PASSWORD to your local MySQL password!
        echo.
    )
)

echo [1/2] Verifying Python packages from requirements.txt...
python -m pip install --quiet -r requirements.txt
if %ERRORLEVEL% neq 0 (
    echo [ERROR] Failed to install packages from requirements.txt.
    pause
    exit /b 1
)

echo [2/2] Launching Streamlit application...
python -m streamlit run app.py
endlocal
