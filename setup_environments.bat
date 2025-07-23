@echo off
echo ============================================================
echo  Integrated Business Management System - Setup Script
echo ============================================================
echo.
echo This script will:
echo 1. Create virtual environments for each system
echo 2. Install dependencies from requirements.txt files
echo 3. Prepare all systems for execution
echo.

set PYTHON_CMD=python
set SYSTEMS=Hotel-Reservation-System Restaurant-Management-System Employee-Management-System Inventory-Management-System Customer-Relationship-Management-System Event-Management-System Financial-Management-System Maintenance-Management-System Central-Integration-System

echo Checking Python installation...
%PYTHON_CMD% --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH!
    echo Please install Python 3.8+ and add it to your PATH.
    pause
    exit /b 1
)

echo Python found! Checking pip...
%PYTHON_CMD% -m pip --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: pip is not available!
    echo Please ensure pip is installed with Python.
    pause
    exit /b 1
)

echo.
echo Creating virtual environments and installing dependencies...
echo.

for %%s in (%SYSTEMS%) do (
    echo ============================================================
    echo Processing: %%s
    echo ============================================================
    
    if exist "%%s" (
        cd "%%s"
        
        echo Creating virtual environment for %%s...
        %PYTHON_CMD% -m venv venv
        if errorlevel 1 (
            echo ERROR: Failed to create virtual environment for %%s
            cd ..
            continue
        )
        
        echo Activating virtual environment...
        call venv\Scripts\activate.bat
        if errorlevel 1 (
            echo ERROR: Failed to activate virtual environment for %%s
            cd ..
            continue
        )
        
        echo Upgrading pip...
        python -m pip install --upgrade pip
        
        if exist "requirements.txt" (
            echo Installing dependencies from requirements.txt...
            pip install -r requirements.txt
            if errorlevel 1 (
                echo WARNING: Some dependencies failed to install for %%s
            ) else (
                echo Dependencies installed successfully for %%s
            )
        ) else (
            echo WARNING: No requirements.txt found for %%s
        )
        
        echo Deactivating virtual environment...
        deactivate
        
        cd ..
        echo Completed setup for %%s
        echo.
    ) else (
        echo WARNING: Directory %%s not found, skipping...
        echo.
    )
)

echo ============================================================
echo Setup Summary
echo ============================================================
echo.
echo Virtual environments created and dependencies installed for:

for %%s in (%SYSTEMS%) do (
    if exist "%%s\venv" (
        echo [✓] %%s
    ) else (
        echo [✗] %%s - Failed or skipped
    )
)

echo.
echo ============================================================
echo Next Steps:
echo ============================================================
echo 1. Ensure MongoDB is installed and running
echo 2. Run start_all_systems_with_venv.bat to start all systems
echo 3. Access the Central Integration Hub at http://localhost:5008
echo.
echo Setup completed!
pause
