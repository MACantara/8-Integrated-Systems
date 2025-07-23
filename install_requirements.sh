#!/bin/bash

if [ $# -eq 0 ]; then
    echo "Usage: ./install_requirements.sh [system-folder-name]"
    echo
    echo "Available systems:"
    echo "- Hotel-Reservation-System"
    echo "- Restaurant-Management-System"
    echo "- Employee-Management-System"
    echo "- Inventory-Management-System"
    echo "- Customer-Relationship-Management-System"
    echo "- Event-Management-System"
    echo "- Financial-Management-System"
    echo "- Maintenance-Management-System"
    echo "- Central-Integration-System"
    echo
    echo "Example: ./install_requirements.sh Hotel-Reservation-System"
    exit 1
fi

SYSTEM_NAME="$1"

if [ ! -d "$SYSTEM_NAME" ]; then
    echo "ERROR: System directory '$SYSTEM_NAME' not found!"
    exit 1
fi

echo "Installing requirements for $SYSTEM_NAME..."
echo

cd "$SYSTEM_NAME"

if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "ERROR: Failed to create virtual environment!"
        cd ..
        exit 1
    fi
fi

echo "Activating virtual environment..."
source venv/bin/activate

echo "Upgrading pip..."
python -m pip install --upgrade pip

if [ -f "requirements.txt" ]; then
    echo "Installing dependencies from requirements.txt..."
    pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "WARNING: Some dependencies failed to install!"
    else
        echo "Dependencies installed successfully!"
    fi
else
    echo "WARNING: No requirements.txt found in $SYSTEM_NAME"
fi

echo "Deactivating virtual environment..."
deactivate

cd ..

echo
echo "Installation completed for $SYSTEM_NAME"
