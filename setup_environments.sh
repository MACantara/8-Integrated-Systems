#!/bin/bash

echo "============================================================"
echo "  Integrated Business Management System - Setup Script"
echo "============================================================"
echo
echo "This script will:"
echo "1. Create virtual environments for each system"
echo "2. Install dependencies from requirements.txt files"
echo "3. Prepare all systems for execution"
echo

PYTHON_CMD="python3"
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

echo "Checking Python installation..."
if ! command -v $PYTHON_CMD &> /dev/null; then
    echo "ERROR: Python3 is not installed or not in PATH!"
    echo "Please install Python 3.8+ and ensure it's accessible as 'python3'"
    exit 1
fi

echo "Python found! Checking pip..."
if ! $PYTHON_CMD -m pip --version &> /dev/null; then
    echo "ERROR: pip is not available!"
    echo "Please ensure pip is installed with Python."
    exit 1
fi

echo
echo "Creating virtual environments and installing dependencies..."
echo

for system in "${SYSTEMS[@]}"; do
    echo "============================================================"
    echo "Processing: $system"
    echo "============================================================"
    
    if [ -d "$system" ]; then
        cd "$system"
        
        echo "Creating virtual environment for $system..."
        $PYTHON_CMD -m venv venv
        if [ $? -ne 0 ]; then
            echo "ERROR: Failed to create virtual environment for $system"
            cd ..
            continue
        fi
        
        echo "Activating virtual environment..."
        source venv/bin/activate
        if [ $? -ne 0 ]; then
            echo "ERROR: Failed to activate virtual environment for $system"
            cd ..
            continue
        fi
        
        echo "Upgrading pip..."
        python -m pip install --upgrade pip
        
        if [ -f "requirements.txt" ]; then
            echo "Installing dependencies from requirements.txt..."
            pip install -r requirements.txt
            if [ $? -ne 0 ]; then
                echo "WARNING: Some dependencies failed to install for $system"
            else
                echo "Dependencies installed successfully for $system"
            fi
        else
            echo "WARNING: No requirements.txt found for $system"
        fi
        
        echo "Deactivating virtual environment..."
        deactivate
        
        cd ..
        echo "Completed setup for $system"
        echo
    else
        echo "WARNING: Directory $system not found, skipping..."
        echo
    fi
done

echo "============================================================"
echo "Setup Summary"
echo "============================================================"
echo

echo "Virtual environments created and dependencies installed for:"

for system in "${SYSTEMS[@]}"; do
    if [ -d "$system/venv" ]; then
        echo "[✓] $system"
    else
        echo "[✗] $system - Failed or skipped"
    fi
done

echo
echo "============================================================"
echo "Next Steps:"
echo "============================================================"
echo "1. Ensure MongoDB is installed and running"
echo "2. Run ./start_all_systems_with_venv.sh to start all systems"
echo "3. Access the Central Integration Hub at http://localhost:5008"
echo
echo "Setup completed!"
