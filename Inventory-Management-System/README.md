# Inventory Management System

A comprehensive inventory management system for tracking stock levels, managing suppliers, and automating purchase orders.

## Features

- **Stock Management**: Track inventory levels with real-time updates
- **Low Stock Alerts**: Automatic notifications when items fall below minimum levels
- **Purchase Orders**: Create and manage purchase orders with suppliers
- **Stock Movements**: Track all inventory transactions and movements
- **Supplier Management**: Maintain supplier information and relationships
- **Category Organization**: Organize items by categories for better management
- **Reports**: Generate inventory reports and analytics

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

3. Access the system at `http://localhost:5003`

## API Endpoints

- `GET /api/inventory` - Get all inventory items
- `GET /api/purchase_orders` - Get purchase orders
- `GET /api/stock_movements` - Get stock movement history
- `GET /api/low_stock_alerts` - Get low stock alerts
- `POST /add_item` - Add new inventory item
- `POST /update_stock` - Update stock levels
- `POST /create_purchase_order` - Create purchase order

## Integration

This system integrates with:
- **Restaurant System**: Food and supply inventory
- **Maintenance System**: Equipment and parts inventory
- **Financial System**: Purchase costs and inventory valuation
- **Central Integration**: Unified inventory tracking
