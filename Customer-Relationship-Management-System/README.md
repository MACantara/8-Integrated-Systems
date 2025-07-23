# Customer Relationship Management System

A comprehensive CRM system for managing customer relationships, leads, interactions, and marketing campaigns.

## Features

- **Customer Management**: Complete customer profiles with contact information and preferences
- **Lead Tracking**: Manage leads from initial contact to conversion
- **Interaction History**: Track all customer interactions and communications
- **Campaign Management**: Create and manage marketing campaigns
- **Lead Scoring**: Score and prioritize leads based on various criteria
- **Customer Analytics**: Generate insights and reports on customer behavior
- **Loyalty Program**: Track customer loyalty points and rewards

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

3. Access the system at `http://localhost:5004`

## API Endpoints

- `GET /api/customers` - Get all customers
- `GET /api/leads` - Get all leads
- `GET /api/interactions` - Get interaction history
- `GET /api/campaigns` - Get marketing campaigns
- `POST /add_customer` - Add new customer
- `POST /add_lead` - Add new lead
- `POST /add_interaction` - Record customer interaction

## Integration

This system integrates with:
- **Hotel System**: Guest profiles and preferences
- **Restaurant System**: Dining preferences and history
- **Event System**: Event attendance and preferences
- **Financial System**: Customer billing and payment history
- **Central Integration**: Unified customer data management
