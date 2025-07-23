@echo off
echo Starting Integrated Business Management System with Virtual Environments...
echo.

echo Checking virtual environments...
set MISSING_VENV=0

for %%s in (Hotel-Reservation-System Restaurant-Management-System Employee-Management-System Inventory-Management-System Customer-Relationship-Management-System Event-Management-System Financial-Management-System Maintenance-Management-System Central-Integration-System) do (
    if not exist "%%s\venv" (
        echo ERROR: Virtual environment not found for %%s
        set MISSING_VENV=1
    )
)

if %MISSING_VENV%==1 (
    echo.
    echo Some virtual environments are missing!
    echo Please run setup_environments.bat first to create them.
    pause
    exit /b 1
)

echo All virtual environments found!
echo.

echo Starting MongoDB (make sure MongoDB is installed)...
start "MongoDB" mongod

echo Waiting for MongoDB to start...
timeout /t 5 /nobreak > nul

echo.
echo Starting Hotel Reservation System (Port 5000)...
start "Hotel System" cmd /k "cd Hotel-Reservation-System && call venv\Scripts\activate.bat && python app.py"

echo Starting Restaurant Management System (Port 5001)...
start "Restaurant System" cmd /k "cd Restaurant-Management-System && call venv\Scripts\activate.bat && python app.py"

echo Starting Employee Management System (Port 5002)...
start "Employee System" cmd /k "cd Employee-Management-System && call venv\Scripts\activate.bat && python app.py"

echo Starting Inventory Management System (Port 5003)...
start "Inventory System" cmd /k "cd Inventory-Management-System && call venv\Scripts\activate.bat && python app.py"

echo Starting CRM System (Port 5004)...
start "CRM System" cmd /k "cd Customer-Relationship-Management-System && call venv\Scripts\activate.bat && python app.py"

echo Starting Event Management System (Port 5005)...
start "Event System" cmd /k "cd Event-Management-System && call venv\Scripts\activate.bat && python app.py"

echo Starting Financial Management System (Port 5006)...
start "Financial System" cmd /k "cd Financial-Management-System && call venv\Scripts\activate.bat && python app.py"

echo Starting Maintenance Management System (Port 5007)...
start "Maintenance System" cmd /k "cd Maintenance-Management-System && call venv\Scripts\activate.bat && python app.py"

echo Waiting for all systems to initialize...
timeout /t 10 /nobreak > nul

echo Starting Central Integration System (Port 5008)...
start "Central Integration" cmd /k "cd Central-Integration-System && call venv\Scripts\activate.bat && python app.py"

echo.
echo All systems are starting up with their virtual environments!
echo.
echo Access URLs:
echo Central Integration Hub: http://localhost:5008
echo Hotel Reservation: http://localhost:5000
echo Restaurant Management: http://localhost:5001
echo Employee Management: http://localhost:5002
echo Inventory Management: http://localhost:5003
echo CRM System: http://localhost:5004
echo Event Management: http://localhost:5005
echo Financial Management: http://localhost:5006
echo Maintenance Management: http://localhost:5007
echo.
echo Note: Each system is running in its own virtual environment
echo Press any key to continue...
pause > nul
