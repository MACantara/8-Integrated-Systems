#!/bin/bash

echo "Starting Integrated Business Management System..."
echo

echo "Starting MongoDB (make sure MongoDB is installed)..."
mongod &
MONGO_PID=$!

echo "Waiting for MongoDB to start..."
sleep 5

echo
echo "Starting Hotel Reservation System (Port 5000)..."
cd Hotel-Reservation-System
python app.py &
cd ..

echo "Starting Restaurant Management System (Port 5001)..."
cd Restaurant-Management-System
python app.py &
cd ..

echo "Starting Employee Management System (Port 5002)..."
cd Employee-Management-System
python app.py &
cd ..

echo "Starting Inventory Management System (Port 5003)..."
cd Inventory-Management-System
python app.py &
cd ..

echo "Starting CRM System (Port 5004)..."
cd Customer-Relationship-Management-System
python app.py &
cd ..

echo "Starting Event Management System (Port 5005)..."
cd Event-Management-System
python app.py &
cd ..

echo "Starting Financial Management System (Port 5006)..."
cd Financial-Management-System
python app.py &
cd ..

echo "Starting Maintenance Management System (Port 5007)..."
cd Maintenance-Management-System
python app.py &
cd ..

echo "Waiting for all systems to initialize..."
sleep 10

echo "Starting Central Integration System (Port 5008)..."
cd Central-Integration-System
python app.py &
cd ..

echo
echo "All systems are starting up!"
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
echo "Press Ctrl+C to stop all systems"

# Wait for user to stop
wait
