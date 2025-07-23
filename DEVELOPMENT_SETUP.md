# Development Setup Guide

This guide will help you set up the development environment for the Integrated Business Management System.

## Quick Setup (Recommended)

### 1. Automatic Setup (All Systems)

**Windows:**
```batch
setup_environments.bat
```

**Linux/Mac:**
```bash
chmod +x setup_environments.sh
./setup_environments.sh
```

This will:
- Create virtual environments for all 9 systems
- Install all dependencies from requirements.txt files
- Prepare all systems for execution

### 2. Start All Systems

**Windows:**
```batch
start_all_systems_with_venv.bat
```

**Linux/Mac:**
```bash
chmod +x start_all_systems_with_venv.sh
./start_all_systems_with_venv.sh
```

## Manual Setup (Individual Systems)

### 1. Install Dependencies for Single System

**Windows:**
```batch
install_requirements.bat [system-name]
```

**Linux/Mac:**
```bash
chmod +x install_requirements.sh
./install_requirements.sh [system-name]
```

Example:
```batch
install_requirements.bat Hotel-Reservation-System
```

### 2. Manual Virtual Environment Setup

For any individual system:

```bash
cd [System-Directory]
python -m venv venv

# Windows
call venv\Scripts\activate.bat

# Linux/Mac
source venv/bin/activate

pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Run Individual System

```bash
cd [System-Directory]

# Windows
call venv\Scripts\activate.bat

# Linux/Mac
source venv/bin/activate

python app.py
```

## System Requirements

### Prerequisites
- **Python 3.8+** (Required)
- **MongoDB** (Required for database)
- **Git** (Optional, for version control)

### Python Packages
Each system uses the following core packages:
- Flask==3.0.0
- Werkzeug==3.0.1
- Jinja2==3.1.2
- pymongo==4.6.0
- python-dateutil==2.8.2

Additional packages:
- **Central Integration System**: requests==2.31.0

## Directory Structure

```
8-Integrated-Systems/
├── Hotel-Reservation-System/
│   ├── venv/                    # Virtual environment
│   ├── app.py                   # Main application
│   ├── requirements.txt         # Dependencies
│   ├── templates/              # HTML templates
│   └── static/                 # CSS/JS files
├── Restaurant-Management-System/
├── Employee-Management-System/
├── Inventory-Management-System/
├── Customer-Relationship-Management-System/
├── Event-Management-System/
├── Financial-Management-System/
├── Maintenance-Management-System/
├── Central-Integration-System/
├── setup_environments.bat      # Setup script (Windows)
├── setup_environments.sh       # Setup script (Linux/Mac)
├── start_all_systems_with_venv.bat  # Startup with venv (Windows)
├── start_all_systems_with_venv.sh   # Startup with venv (Linux/Mac)
├── install_requirements.bat    # Individual system setup (Windows)
├── install_requirements.sh     # Individual system setup (Linux/Mac)
└── README.md                   # Main documentation
```

## Development Workflow

### 1. Initial Setup
```bash
# Clone or download the project
cd 8-Integrated-Systems

# Run setup script
./setup_environments.sh  # Linux/Mac
# OR
setup_environments.bat   # Windows
```

### 2. Daily Development
```bash
# Start all systems
./start_all_systems_with_venv.sh  # Linux/Mac
# OR
start_all_systems_with_venv.bat   # Windows

# Access Central Hub
# http://localhost:5008
```

### 3. Working on Individual Systems
```bash
cd [System-Directory]
source venv/bin/activate  # Linux/Mac
# OR
call venv\Scripts\activate.bat  # Windows

# Make your changes
python app.py

# Test your changes
# Access system at its specific port
```

### 4. Adding New Dependencies
```bash
cd [System-Directory]
source venv/bin/activate

# Install new package
pip install [package-name]

# Update requirements.txt
pip freeze > requirements.txt
```

## Troubleshooting

### Common Issues

1. **Python not found**
   - Ensure Python 3.8+ is installed
   - Add Python to your system PATH

2. **Virtual environment creation fails**
   - Check Python installation
   - Ensure you have write permissions in the directory

3. **Dependencies installation fails**
   - Update pip: `python -m pip install --upgrade pip`
   - Check internet connection
   - Try installing packages individually

4. **MongoDB connection errors**
   - Ensure MongoDB is installed and running
   - Check MongoDB service status
   - Verify MongoDB is running on default port (27017)

5. **Port conflicts**
   - Check if other applications are using the ports (5000-5008)
   - Stop conflicting applications or change ports in app.py files

### Reset Environment

To completely reset a system's environment:

```bash
cd [System-Directory]
rm -rf venv  # Linux/Mac
# OR
rmdir /s venv  # Windows

# Then run setup again
../install_requirements.sh [System-Directory]  # Linux/Mac
# OR
..\install_requirements.bat [System-Directory]  # Windows
```

## Performance Tips

1. **Use SSD storage** for faster virtual environment creation
2. **Close unused terminals** to free up system resources
3. **Monitor system resources** when running all 9 systems simultaneously
4. **Use development mode** by setting `debug=True` in app.py files

## Security Notes

- Virtual environments isolate dependencies between systems
- Each system runs on a different port for security
- In production, use proper authentication and HTTPS
- Regularly update dependencies for security patches

## Next Steps

After setup:
1. Start with the Central Integration Hub (Port 5008)
2. Explore individual systems through the hub
3. Check system logs for any issues
4. Begin customizing systems for your specific needs
