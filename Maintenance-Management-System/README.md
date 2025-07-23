# Maintenance Management System

A comprehensive maintenance management system for asset tracking, work order management, and preventive maintenance scheduling.

## Features

- **Asset Management**: Track all assets with detailed information and maintenance history
- **Work Order Management**: Create, assign, and track work orders from creation to completion
- **Preventive Maintenance**: Schedule recurring maintenance tasks to prevent breakdowns
- **Technician Management**: Manage maintenance staff with specializations and workload tracking
- **Maintenance Scheduling**: Automated scheduling of maintenance tasks based on frequency
- **Cost Tracking**: Monitor maintenance costs and budget allocation
- **Asset Status Monitoring**: Real-time status of all assets and equipment
- **Maintenance Reports**: Generate reports on maintenance activities and asset performance

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

3. Access the system at `http://localhost:5007`

## API Endpoints

- `GET /api/assets` - Get all assets
- `GET /api/work_orders` - Get all work orders
- `GET /api/schedules` - Get maintenance schedules
- `GET /api/technicians` - Get technician information
- `POST /add_asset` - Add new asset
- `POST /create_work_order` - Create new work order
- `POST /create_schedule` - Create maintenance schedule

## Integration

This system integrates with:
- **Hotel System**: Room and facility maintenance
- **Restaurant System**: Kitchen equipment maintenance
- **Employee System**: Technician scheduling and assignments
- **Inventory System**: Maintenance parts and supplies
- **Financial System**: Maintenance costs and asset depreciation
- **Central Integration**: Unified maintenance coordination
