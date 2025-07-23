#!/bin/bash

echo "Starting Integrated Business Management System with Virtual Environments..."
echo

SYSTEMS=(
    "Hotel-Reservation-System"
    "Restaurant-Management-System"
    "Employee-Management-System"
    "Inventory-Management-System"
    "Customer-Relationship-Management-System"
    "Event-Management-System"
    "Financial-Management-System"
    "Maintenance-Management-System"
    "Central-Integration-System"
)

echo "Checking virtual environments..."
MISSING_VENV=0

for system in "${SYSTEMS[@]}"; do
    if [ ! -d "$system/venv" ]; then
        echo "ERROR: Virtual environment not found for $system"
        MISSING_VENV=1
    fi
done

if [ $MISSING_VENV -eq 1 ]; then
    echo
    echo "Some virtual environments are missing!"
    echo "Please run ./setup_environments.sh first to create them."
    exit 1
fi

echo "All virtual environments found!"
echo

echo "Starting MongoDB (make sure MongoDB is installed)..."
mongod &
MONGO_PID=$!

echo "Waiting for MongoDB to start..."
sleep 5

echo
echo "Starting Hotel Reservation System (Port 5000)..."
cd Hotel-Reservation-System
source venv/bin/activate
python app.py &
deactivate
cd ..

echo "Starting Restaurant Management System (Port 5001)..."
cd Restaurant-Management-System
source venv/bin/activate
python app.py &
deactivate
cd ..

echo "Starting Employee Management System (Port 5002)..."
cd Employee-Management-System
source venv/bin/activate
python app.py &
deactivate
cd ..

echo "Starting Inventory Management System (Port 5003)..."
cd Inventory-Management-System
source venv/bin/activate
python app.py &
deactivate
cd ..

echo "Starting CRM System (Port 5004)..."
cd Customer-Relationship-Management-System
source venv/bin/activate
python app.py &
deactivate
cd ..

echo "Starting Event Management System (Port 5005)..."
cd Event-Management-System
source venv/bin/activate
python app.py &
deactivate
cd ..

echo "Starting Financial Management System (Port 5006)..."
cd Financial-Management-System
source venv/bin/activate
python app.py &
deactivate
cd ..

echo "Starting Maintenance Management System (Port 5007)..."
cd Maintenance-Management-System
source venv/bin/activate
python app.py &
deactivate
cd ..

echo "Waiting for all systems to initialize..."
sleep 10

echo "Starting Central Integration System (Port 5008)..."
cd Central-Integration-System
source venv/bin/activate
python app.py &
deactivate
cd ..

echo
echo "All systems are starting up with their virtual environments!"
echo
echo "Access URLs:"
echo "Central Integration Hub: http://localhost:5008"
echo "Hotel Reservation: http://localhost:5000"
echo "Restaurant Management: http://localhost:5001"
echo "Employee Management: http://localhost:5002"
echo "Inventory Management: http://localhost:5003"
echo "CRM System: http://localhost:5004"
echo "Event Management: http://localhost:5005"
echo "Financial Management: http://localhost:5006"
echo "Maintenance Management: http://localhost:5007"
echo
echo "Note: Each system is running in its own virtual environment"
echo "Press Ctrl+C to stop all systems"

# Function to cleanup on exit
cleanup() {
    echo "Stopping all systems..."
    jobs -p | xargs -r kill
    if [ ! -z "$MONGO_PID" ]; then
        kill $MONGO_PID 2>/dev/null
    fi
    exit 0
}

# Set trap to cleanup on script exit
trap cleanup SIGINT SIGTERM

# Wait for user to stop
wait
