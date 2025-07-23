@echo off
echo Starting Integrated Business Management System...
echo.

echo Starting MongoDB (make sure MongoDB is installed)...
start "MongoDB" mongod

echo Waiting for MongoDB to start...
timeout /t 5 /nobreak > nul

echo.
echo Starting Hotel Reservation System (Port 5000)...
start "Hotel System" cmd /k "cd Hotel-Reservation-System && python app.py"

echo Starting Restaurant Management System (Port 5001)...
start "Restaurant System" cmd /k "cd Restaurant-Management-System && python app.py"

echo Starting Employee Management System (Port 5002)...
start "Employee System" cmd /k "cd Employee-Management-System && python app.py"

echo Starting Inventory Management System (Port 5003)...
start "Inventory System" cmd /k "cd Inventory-Management-System && python app.py"

echo Starting CRM System (Port 5004)...
start "CRM System" cmd /k "cd Customer-Relationship-Management-System && python app.py"

echo Starting Event Management System (Port 5005)...
start "Event System" cmd /k "cd Event-Management-System && python app.py"

echo Starting Financial Management System (Port 5006)...
start "Financial System" cmd /k "cd Financial-Management-System && python app.py"

echo Starting Maintenance Management System (Port 5007)...
start "Maintenance System" cmd /k "cd Maintenance-Management-System && python app.py"

echo Waiting for all systems to initialize...
timeout /t 10 /nobreak > nul

echo Starting Central Integration System (Port 5008)...
start "Central Integration" cmd /k "cd Central-Integration-System && python app.py"

echo.
echo All systems are starting up!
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
echo Press any key to continue...
pause > nul
