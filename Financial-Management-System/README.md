# Financial Management System

A comprehensive financial management system for accounting, invoicing, billing, and financial reporting.

## Features

- **Account Management**: Manage chart of accounts with different account types
- **Transaction Recording**: Record all financial transactions with proper categorization
- **Invoice Management**: Create, send, and track customer invoices
- **Bill Management**: Track vendor bills and payment due dates
- **Financial Reporting**: Generate profit & loss, balance sheet, and cash flow reports
- **Budget Tracking**: Create and monitor budgets against actual performance
- **Payment Processing**: Track payments and outstanding balances
- **Expense Categorization**: Organize expenses by categories for better analysis

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

3. Access the system at `http://localhost:5006`

## API Endpoints

- `GET /api/accounts` - Get chart of accounts
- `GET /api/transactions` - Get all transactions
- `GET /api/invoices` - Get all invoices
- `GET /api/bills` - Get all bills
- `POST /add_account` - Add new account
- `POST /add_transaction` - Record new transaction
- `POST /create_invoice` - Create new invoice

## Integration

This system integrates with:
- **Hotel System**: Room revenue and guest billing
- **Restaurant System**: Food and beverage revenue
- **Employee System**: Payroll and HR expenses
- **Event System**: Event revenue and costs
- **Inventory System**: Purchase costs and inventory valuation
- **Maintenance System**: Maintenance costs and asset depreciation
- **Central Integration**: Unified financial reporting
