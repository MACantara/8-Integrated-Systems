# Integrated Business Management System

A comprehensive system of systems designed for hospitality and business management, featuring 8 integrated subsystems with a centralized MongoDB database and cross-system integration capabilities.

## System Architecture

This system consists of 8 independent but integrated management systems:

### 1. Hotel Reservation System (Port 5000)
- Room booking and management
- Guest check-in/check-out
- Room availability tracking
- Customer reservations

### 2. Restaurant Management System (Port 5001)
- Menu management
- Table reservations
- Order processing
- Kitchen operations

### 3. Employee Management System (Port 5002)
- Employee records and profiles
- Attendance tracking
- Shift scheduling
- Payroll management

### 4. Inventory Management System (Port 5003)
- Stock tracking and management
- Purchase orders
- Low stock alerts
- Supplier management

### 5. Customer Relationship Management System (Port 5004)
- Customer profiles and history
- Lead management
- Marketing campaigns
- Customer interactions

### 6. Event Management System (Port 5005)
- Event planning and booking
- Venue management
- Service coordination
- Event scheduling

### 7. Financial Management System (Port 5006)
- Accounting and bookkeeping
- Invoice and bill management
- Financial reporting
- Budget tracking

### 8. Maintenance Management System (Port 5007)
- Asset management
- Work order tracking
- Preventive maintenance scheduling
- Technician management

### 9. Central Integration System (Port 5008)
- System monitoring and health checks
- Cross-system data synchronization
- Unified dashboard
- Integration logging and reporting

## Technology Stack

- **Backend**: Python Flask
- **Frontend**: HTML, CSS, JavaScript
- **Styling**: Tailwind CSS (via CDN)
- **Icons**: Bootstrap Icons
- **Database**: MongoDB (centralized)
- **Integration**: RESTful APIs

## Installation and Setup

### Prerequisites
- Python 3.8 or higher
- MongoDB installed and running
- Git (optional)

### Step 1: Automatic Setup (Recommended)

**Windows:**
```batch
setup_environments.bat
```

**Linux/Mac:**
```bash
chmod +x setup_environments.sh
./setup_environments.sh
```

This will automatically:
- Create virtual environments for all systems
- Install all dependencies from requirements.txt files
- Prepare all systems for execution

### Step 1 Alternative: Manual Dependencies Installation
Navigate to each system directory and install dependencies:

```bash
# For each system directory
cd Hotel-Reservation-System
python -m venv venv
# Windows: call venv\Scripts\activate.bat
# Linux/Mac: source venv/bin/activate
pip install -r requirements.txt

# Repeat for all other systems...
```

### Step 2: Start MongoDB
Ensure MongoDB is running on your system:
```bash
mongod
```

### Step 3: Start All Systems

**Option A: With Virtual Environments (Recommended)**

**Windows:**
```batch
start_all_systems_with_venv.bat
```

**Linux/Mac:**
```bash
chmod +x start_all_systems_with_venv.sh
./start_all_systems_with_venv.sh
```

**Option B: Direct Execution (if using global Python)**

**Windows:**
```batch
start_all_systems.bat
```

**Linux/Mac:**
```bash
chmod +x start_all_systems.sh
./start_all_systems.sh
```

**Option C: Manual Startup**
Run each system in a separate terminal window:

```bash
# Terminal 1 - Hotel System
cd Hotel-Reservation-System
python app.py

# Terminal 2 - Restaurant System
cd Restaurant-Management-System
python app.py

# Terminal 3 - Employee System
cd Employee-Management-System
python app.py

# Terminal 4 - Inventory System
cd Inventory-Management-System
python app.py

# Terminal 5 - CRM System
cd Customer-Relationship-Management-System
python app.py

# Terminal 6 - Event System
cd Event-Management-System
python app.py

# Terminal 7 - Financial System
cd Financial-Management-System
python app.py

# Terminal 8 - Maintenance System
cd Maintenance-Management-System
python app.py

# Terminal 9 - Central Integration System
cd Central-Integration-System
python app.py
```

### Step 4: Access the Systems

- **Central Integration Hub**: http://localhost:5008
- **Hotel Reservation System**: http://localhost:5000
- **Restaurant Management**: http://localhost:5001
- **Employee Management**: http://localhost:5002
- **Inventory Management**: http://localhost:5003
- **CRM System**: http://localhost:5004
- **Event Management**: http://localhost:5005
- **Financial Management**: http://localhost:5006
- **Maintenance Management**: http://localhost:5007

## System Integration Features

### Cross-System Data Flow
- **Hotel ↔ Restaurant**: Guest dining reservations
- **Hotel ↔ CRM**: Guest profile management
- **Event ↔ Restaurant**: Event catering services
- **Employee ↔ All Systems**: Staff assignments and scheduling
- **Inventory ↔ Restaurant**: Food and supply management
- **Financial ↔ All Systems**: Revenue and expense tracking
- **Maintenance ↔ All Systems**: Asset and facility management

### Central Integration Hub Features
- **System Health Monitoring**: Real-time status of all subsystems
- **Unified Dashboard**: Consolidated view of all business metrics
- **Cross-System Search**: Search data across all systems
- **Data Synchronization**: Automated data sync between systems
- **Integration Logging**: Track all system interactions
- **Unified Reporting**: Generate reports across multiple systems

## API Endpoints

Each system provides RESTful API endpoints for integration:

### Common Endpoints (Available in all systems)
- `GET /api/status` - System health check
- `GET /api/{resource}` - Get all resources
- `POST /api/{resource}` - Create new resource

### Central Integration System Endpoints
- `GET /api/systems` - Get all system configurations
- `GET /api/logs` - Get integration logs
- `GET /api/alerts` - Get system alerts
- `POST /sync_data` - Trigger data synchronization

## Database Schema

The system uses MongoDB with the following database structure:
- `hotel_db` - Hotel reservations and room data
- `restaurant_db` - Menu, orders, and reservations
- `employee_db` - Employee records and attendance
- `inventory_db` - Stock and purchase orders
- `crm_db` - Customer and lead data
- `event_db` - Events and venue bookings
- `financial_db` - Transactions and accounting data
- `maintenance_db` - Assets and work orders
- `integration_db` - Cross-system logs and sync data

## Development and Customization

### Adding New Systems
1. Create a new Flask application following the existing pattern
2. Implement standard API endpoints
3. Add system configuration to Central Integration System
4. Update database connections and sync logic

### Customizing Integration
- Modify the Central Integration System to add new data flows
- Update sync logic in `/sync_data` endpoint
- Add new dashboard widgets for custom metrics

### Extending Functionality
- Each system can be extended independently
- Add new API endpoints for additional features
- Implement custom business logic in individual systems

## Security Considerations

- Each system uses session-based authentication
- API endpoints should be secured in production
- Database connections should use authentication
- Implement proper input validation and sanitization
- Use HTTPS in production environments

## Deployment

### Production Deployment
1. Use a production WSGI server (e.g., Gunicorn)
2. Set up reverse proxy (e.g., Nginx)
3. Configure MongoDB replica sets for high availability
4. Implement proper logging and monitoring
5. Set up backup and disaster recovery procedures

### Docker Deployment
Consider containerizing each system for easier deployment and scaling.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly across all systems
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support and questions, please refer to the documentation or create an issue in the project repository.
