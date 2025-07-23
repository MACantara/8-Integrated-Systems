# Event Management System

A comprehensive event management system for planning, booking, and coordinating events with venue and service management.

## Features

- **Event Planning**: Create and manage events with detailed information
- **Venue Management**: Manage multiple venues with capacity and amenities
- **Service Booking**: Book additional services like catering, AV equipment, decorations
- **Staff Assignment**: Assign staff members to events with role management
- **Availability Checking**: Real-time venue availability checking
- **Calendar View**: Visual calendar for event scheduling
- **Event Status Tracking**: Track event progress from planning to completion
- **Financial Tracking**: Monitor event budgets and costs

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

3. Access the system at `http://localhost:5005`

## API Endpoints

- `GET /api/events` - Get all events
- `GET /api/venues` - Get all venues
- `GET /api/services` - Get available services
- `GET /api/bookings` - Get service bookings
- `POST /add_event` - Create new event
- `POST /book_service` - Book event service
- `POST /assign_staff` - Assign staff to event

## Integration

This system integrates with:
- **Hotel System**: Event accommodation packages
- **Restaurant System**: Event catering services
- **Employee System**: Staff assignments and scheduling
- **Financial System**: Event billing and revenue tracking
- **Central Integration**: Unified event coordination
