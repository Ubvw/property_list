@echo off
setlocal EnableExtensions

cd /d "%~dp0"

set "PYTHON_CMD="
py -3 -c "import sys" >nul 2>&1 && set "PYTHON_CMD=py -3"
if defined PYTHON_CMD goto have_py
python3 -c "import sys" >nul 2>&1 && set "PYTHON_CMD=python3"
if defined PYTHON_CMD goto have_py
python -c "import sys" >nul 2>&1 && set "PYTHON_CMD=python"
if defined PYTHON_CMD goto have_py

echo.
echo Could not find Python 3 on this computer.
echo Install Python 3.10 or newer from https://www.python.org/downloads/
echo On Windows, enable "Add python.exe to PATH" during setup, or install the "py" launcher.
echo.
pause
exit /b 1

:have_py
if exist ".venv\Scripts\python.exe" goto have_venv

echo Creating virtual environment in .venv ...
%PYTHON_CMD% -m venv .venv
if errorlevel 1 (
    echo Failed to create the virtual environment.
    pause
    exit /b 1
)

:have_venv
set "VENV_PY=%~dp0.venv\Scripts\python.exe"

echo Upgrading pip ...
"%VENV_PY%" -m pip install --upgrade pip
if errorlevel 1 (
    echo Failed to upgrade pip.
    pause
    exit /b 1
)

echo Installing packages from requirements.txt ...
"%VENV_PY%" -m pip install -r "%~dp0requirements.txt"
if errorlevel 1 (
    echo Failed to install requirements.
    pause
    exit /b 1
)

echo Starting Streamlit ...
"%VENV_PY%" -m streamlit run "%~dp0app.py"
if errorlevel 1 pause
exit /b %ERRORLEVEL%
