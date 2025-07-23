# Central Integration System

The central hub for monitoring, integrating, and coordinating all subsystems in the integrated business management ecosystem.

## Features

- **System Health Monitoring**: Real-time monitoring of all subsystem status and availability
- **Unified Dashboard**: Consolidated view of key metrics from all systems
- **Cross-System Search**: Search for data across all integrated systems
- **Data Synchronization**: Automated and manual data sync between systems
- **Integration Logging**: Track all system interactions and data flows
- **System Alerts**: Monitor and alert on system issues and integration failures
- **Unified Reporting**: Generate comprehensive reports spanning multiple systems
- **API Gateway**: Central access point for all system APIs

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Ensure all other systems are running on their respective ports

3. Run the application:
```bash
python app.py
```

4. Access the system at `http://localhost:5008`

## System Monitoring

The Central Integration System monitors the following subsystems:

- **Hotel Reservation System** (Port 5000)
- **Restaurant Management System** (Port 5001)
- **Employee Management System** (Port 5002)
- **Inventory Management System** (Port 5003)
- **CRM System** (Port 5004)
- **Event Management System** (Port 5005)
- **Financial Management System** (Port 5006)
- **Maintenance Management System** (Port 5007)

## API Endpoints

- `GET /api/systems` - Get all system configurations and status
- `GET /api/logs` - Get integration logs
- `GET /api/alerts` - Get system alerts
- `GET /system_status` - Get real-time status of all systems
- `POST /sync_data` - Trigger data synchronization across systems

## Dashboard Features

- **System Status Overview**: Visual indicators of all system health
- **Business Metrics**: Key performance indicators from all systems
- **Recent Activities**: Latest activities across all systems
- **Integration Statistics**: Data sync status and integration health
- **Quick Actions**: Common administrative tasks and system controls

## Integration Capabilities

- **Data Flow Management**: Control how data flows between systems
- **Conflict Resolution**: Handle data conflicts during synchronization
- **Event Broadcasting**: Notify all relevant systems of important events
- **Cross-System Transactions**: Coordinate transactions spanning multiple systems
- **Unified Authentication**: Single sign-on across all systems (future enhancement)

## Monitoring and Alerts

- **Health Checks**: Regular ping tests to ensure system availability
- **Performance Monitoring**: Track response times and system performance
- **Error Tracking**: Log and alert on system errors and exceptions
- **Capacity Monitoring**: Monitor system resources and usage patterns
- **Integration Metrics**: Track data sync success rates and timing
