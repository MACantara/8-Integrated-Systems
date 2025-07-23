# Employee Management System

A comprehensive employee management system for handling HR operations, attendance tracking, payroll, and workforce management.

## Features

- **Employee Records**: Complete employee profiles with personal and professional information
- **Attendance Tracking**: Clock-in/clock-out system with attendance reports
- **Shift Management**: Schedule and manage employee shifts across departments
- **Payroll Processing**: Calculate wages, overtime, bonuses, and deductions
- **Department Management**: Organize employees by departments and positions
- **API Integration**: RESTful endpoints for system integration

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

3. Access the system at `http://localhost:5002`

## API Endpoints

- `GET /api/employees` - Get all employees
- `GET /api/attendance` - Get attendance records
- `GET /api/shifts` - Get shift schedules
- `GET /api/payroll` - Get payroll records
- `POST /add_employee` - Add new employee
- `POST /record_attendance` - Record attendance
- `POST /create_shift` - Create shift schedule

## Integration

This system integrates with:
- **All Systems**: Employee assignments and access control
- **Financial System**: Payroll and expense tracking
- **Central Integration**: Unified employee data management
