# Restaurant Management System

A comprehensive restaurant management system for handling menu items, table reservations, orders, and kitchen operations.

## Features

- **Menu Management**: Create and manage menu items with categories, prices, and availability
- **Table Reservations**: Handle table bookings with customer information and special requests
- **Order Management**: Process orders from tables with real-time kitchen updates
- **Kitchen Dashboard**: Track order status from preparation to completion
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

3. Access the system at `http://localhost:5001`

## API Endpoints

- `GET /api/menu` - Get all menu items
- `GET /api/reservations` - Get all reservations
- `GET /api/orders` - Get all orders
- `POST /make_reservation` - Create new reservation
- `POST /place_order` - Place new order

## Integration

This system integrates with the centralized MongoDB database and can communicate with other systems in the ecosystem including the Hotel Reservation System for guest dining services.
