@echo off
if "%1"=="" (
    echo Usage: install_requirements.bat [system-folder-name]
    echo.
    echo Available systems:
    echo - Hotel-Reservation-System
    echo - Restaurant-Management-System
    echo - Employee-Management-System
    echo - Inventory-Management-System
    echo - Customer-Relationship-Management-System
    echo - Event-Management-System
    echo - Financial-Management-System
    echo - Maintenance-Management-System
    echo - Central-Integration-System
    echo.
    echo Example: install_requirements.bat Hotel-Reservation-System
    pause
    exit /b 1
)

set SYSTEM_NAME=%1

if not exist "%SYSTEM_NAME%" (
    echo ERROR: System directory '%SYSTEM_NAME%' not found!
    pause
    exit /b 1
)

echo Installing requirements for %SYSTEM_NAME%...
echo.

cd "%SYSTEM_NAME%"

if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment!
        cd ..
        pause
        exit /b 1
    )
)

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Upgrading pip...
python -m pip install --upgrade pip

if exist "requirements.txt" (
    echo Installing dependencies from requirements.txt...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo WARNING: Some dependencies failed to install!
    ) else (
        echo Dependencies installed successfully!
    )
) else (
    echo WARNING: No requirements.txt found in %SYSTEM_NAME%
)

echo Deactivating virtual environment...
deactivate

cd ..

echo.
echo Installation completed for %SYSTEM_NAME%
pause
