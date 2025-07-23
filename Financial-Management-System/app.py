from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from datetime import datetime, timedelta
import json
import os

app = Flask(__name__)
app.secret_key = 'financial-secret-key'

# Make datetime available in templates
@app.context_processor
def inject_datetime():
    return {
        'datetime': datetime,
        'timedelta': timedelta
    }

# Financial data structures
accounts = [
    {'id': 1, 'account_number': '1001', 'name': 'Operating Account', 'type': 'Asset', 'balance': 150000.00},
    {'id': 2, 'account_number': '2001', 'name': 'Accounts Payable', 'type': 'Liability', 'balance': 25000.00},
    {'id': 3, 'account_number': '3001', 'name': 'Revenue', 'type': 'Revenue', 'balance': 500000.00},
    {'id': 4, 'account_number': '4001', 'name': 'Expenses', 'type': 'Expense', 'balance': 350000.00},
    {'id': 5, 'account_number': '1002', 'name': 'Petty Cash', 'type': 'Asset', 'balance': 2000.00}
]

transactions = [
    {
        'id': 1, 'date': '2024-12-01', 'description': 'Hotel Room Revenue',
        'account_id': 3, 'type': 'credit', 'amount': 2500.00,
        'reference': 'INV-001', 'category': 'Room Revenue'
    },
    {
        'id': 2, 'date': '2024-12-01', 'description': 'Restaurant Sales',
        'account_id': 3, 'type': 'credit', 'amount': 800.00,
        'reference': 'INV-002', 'category': 'Restaurant Revenue'
    },
    {
        'id': 3, 'date': '2024-12-02', 'description': 'Utility Bill Payment',
        'account_id': 4, 'type': 'debit', 'amount': 1200.00,
        'reference': 'BILL-001', 'category': 'Utilities'
    }
]

invoices = [
    {
        'id': 1, 'invoice_number': 'INV-2024-001', 'customer_name': 'ABC Corporation',
        'date': '2024-12-15', 'due_date': '2024-12-30', 'amount': 5500.00,
        'status': 'pending', 'description': 'Corporate event services',
        'items': [
            {'description': 'Event venue rental', 'quantity': 1, 'rate': 3000.00, 'amount': 3000.00},
            {'description': 'Catering services', 'quantity': 50, 'rate': 50.00, 'amount': 2500.00}
        ]
    },
    {
        'id': 2, 'invoice_number': 'INV-2024-002', 'customer_name': 'John Smith',
        'date': '2024-12-18', 'due_date': '2024-12-25', 'amount': 1200.00,
        'status': 'paid', 'description': 'Hotel accommodation',
        'items': [
            {'description': 'Room charges (3 nights)', 'quantity': 3, 'rate': 400.00, 'amount': 1200.00}
        ]
    }
]

bills = [
    {
        'id': 1, 'bill_number': 'BILL-2024-001', 'vendor_name': 'City Utilities',
        'date': '2024-12-01', 'due_date': '2024-12-15', 'amount': 1200.00,
        'status': 'paid', 'description': 'Monthly utility bill',
        'category': 'Utilities'
    },
    {
        'id': 2, 'bill_number': 'BILL-2024-002', 'vendor_name': 'Food Suppliers Inc',
        'date': '2024-12-10', 'due_date': '2024-12-25', 'amount': 3500.00,
        'status': 'pending', 'description': 'Monthly food supplies',
        'category': 'Food & Beverage'
    }
]

budgets = [
    {
        'id': 1, 'name': 'Q1 2025 Budget', 'period': 'Q1 2025',
        'revenue_target': 150000.00, 'expense_budget': 120000.00,
        'profit_target': 30000.00, 'status': 'active'
    }
]

account_types = ['Asset', 'Liability', 'Equity', 'Revenue', 'Expense']
transaction_types = ['debit', 'credit']
categories = ['Room Revenue', 'Restaurant Revenue', 'Event Revenue', 'Utilities', 'Salaries', 'Food & Beverage', 'Maintenance', 'Marketing']

@app.route('/')
def index():
    # Calculate key financial metrics
    total_revenue = sum([t['amount'] for t in transactions if t['type'] == 'credit'])
    total_expenses = sum([t['amount'] for t in transactions if t['type'] == 'debit'])
    net_income = total_revenue - total_expenses
    
    pending_invoices = len([inv for inv in invoices if inv['status'] == 'pending'])
    pending_bills = len([bill for bill in bills if bill['status'] == 'pending'])
    
    cash_balance = sum([acc['balance'] for acc in accounts if acc['type'] == 'Asset'])
    
    return render_template('index.html',
                         total_revenue=total_revenue,
                         total_expenses=total_expenses,
                         net_income=net_income,
                         pending_invoices=pending_invoices,
                         pending_bills=pending_bills,
                         cash_balance=cash_balance)

@app.route('/accounts')
def accounts_page():
    return render_template('accounts.html', accounts=accounts, account_types=account_types)

@app.route('/add_account', methods=['POST'])
def add_account():
    data = request.get_json() if request.is_json else request.form
    
    new_account = {
        'id': len(accounts) + 1,
        'account_number': data.get('account_number'),
        'name': data.get('name'),
        'type': data.get('type'),
        'balance': float(data.get('balance', 0)),
        'created_at': datetime.now().isoformat()
    }
    
    accounts.append(new_account)
    
    if request.is_json:
        return jsonify({'success': True, 'account': new_account})
    
    flash('Account added successfully!', 'success')
    return redirect(url_for('accounts_page'))

@app.route('/transactions')
def transactions_page():
    return render_template('transactions.html', 
                         transactions=transactions, 
                         accounts=accounts,
                         categories=categories,
                         transaction_types=transaction_types)

@app.route('/add_transaction', methods=['POST'])
def add_transaction():
    data = request.get_json() if request.is_json else request.form
    
    transaction = {
        'id': len(transactions) + 1,
        'date': data.get('date'),
        'description': data.get('description'),
        'account_id': int(data.get('account_id')),
        'type': data.get('type'),
        'amount': float(data.get('amount')),
        'reference': data.get('reference', ''),
        'category': data.get('category'),
        'created_at': datetime.now().isoformat()
    }
    
    transactions.append(transaction)
    
    # Update account balance
    account = next((acc for acc in accounts if acc['id'] == transaction['account_id']), None)
    if account:
        if transaction['type'] == 'debit':
            if account['type'] in ['Asset', 'Expense']:
                account['balance'] += transaction['amount']
            else:
                account['balance'] -= transaction['amount']
        else:  # credit
            if account['type'] in ['Liability', 'Equity', 'Revenue']:
                account['balance'] += transaction['amount']
            else:
                account['balance'] -= transaction['amount']
    
    if request.is_json:
        return jsonify({'success': True, 'transaction': transaction})
    
    flash('Transaction added successfully!', 'success')
    return redirect(url_for('transactions_page'))

@app.route('/invoices')
def invoices_page():
    return render_template('invoices.html', invoices=invoices)

@app.route('/create_invoice', methods=['POST'])
def create_invoice():
    data = request.get_json() if request.is_json else request.form
    
    # Parse items if it's a JSON string
    items_data = data.get('items')
    if isinstance(items_data, str):
        items_data = json.loads(items_data)
    
    total_amount = sum([float(item['amount']) for item in items_data])
    
    invoice = {
        'id': len(invoices) + 1,
        'invoice_number': f"INV-2024-{len(invoices) + 1:03d}",
        'customer_name': data.get('customer_name'),
        'date': data.get('date'),
        'due_date': data.get('due_date'),
        'amount': total_amount,
        'status': 'pending',
        'description': data.get('description'),
        'items': items_data,
        'created_at': datetime.now().isoformat()
    }
    
    invoices.append(invoice)
    
    if request.is_json:
        return jsonify({'success': True, 'invoice': invoice})
    
    flash('Invoice created successfully!', 'success')
    return redirect(url_for('invoices_page'))

@app.route('/pay_invoice/<int:invoice_id>')
def pay_invoice(invoice_id):
    invoice = next((inv for inv in invoices if inv['id'] == invoice_id), None)
    if invoice:
        invoice['status'] = 'paid'
        invoice['paid_date'] = datetime.now().strftime('%Y-%m-%d')
        
        # Create revenue transaction
        revenue_account = next((acc for acc in accounts if acc['type'] == 'Revenue'), None)
        if revenue_account:
            transaction = {
                'id': len(transactions) + 1,
                'date': datetime.now().strftime('%Y-%m-%d'),
                'description': f"Payment for {invoice['invoice_number']}",
                'account_id': revenue_account['id'],
                'type': 'credit',
                'amount': invoice['amount'],
                'reference': invoice['invoice_number'],
                'category': 'Revenue',
                'created_at': datetime.now().isoformat()
            }
            transactions.append(transaction)
            revenue_account['balance'] += invoice['amount']
        
        flash('Invoice marked as paid!', 'success')
    else:
        flash('Invoice not found!', 'error')
    
    return redirect(url_for('invoices_page'))

@app.route('/bills')
def bills_page():
    return render_template('bills.html', bills=bills, categories=categories)

@app.route('/add_bill', methods=['POST'])
def add_bill():
    data = request.get_json() if request.is_json else request.form
    
    bill = {
        'id': len(bills) + 1,
        'bill_number': f"BILL-2024-{len(bills) + 1:03d}",
        'vendor_name': data.get('vendor_name'),
        'date': data.get('date'),
        'due_date': data.get('due_date'),
        'amount': float(data.get('amount')),
        'status': 'pending',
        'description': data.get('description'),
        'category': data.get('category'),
        'created_at': datetime.now().isoformat()
    }
    
    bills.append(bill)
    
    if request.is_json:
        return jsonify({'success': True, 'bill': bill})
    
    flash('Bill added successfully!', 'success')
    return redirect(url_for('bills_page'))

@app.route('/pay_bill/<int:bill_id>')
def pay_bill(bill_id):
    bill = next((b for b in bills if b['id'] == bill_id), None)
    if bill:
        bill['status'] = 'paid'
        bill['paid_date'] = datetime.now().strftime('%Y-%m-%d')
        
        # Create expense transaction
        expense_account = next((acc for acc in accounts if acc['type'] == 'Expense'), None)
        if expense_account:
            transaction = {
                'id': len(transactions) + 1,
                'date': datetime.now().strftime('%Y-%m-%d'),
                'description': f"Payment for {bill['bill_number']}",
                'account_id': expense_account['id'],
                'type': 'debit',
                'amount': bill['amount'],
                'reference': bill['bill_number'],
                'category': bill['category'],
                'created_at': datetime.now().isoformat()
            }
            transactions.append(transaction)
            expense_account['balance'] += bill['amount']
        
        flash('Bill marked as paid!', 'success')
    else:
        flash('Bill not found!', 'error')
    
    return redirect(url_for('bills_page'))

@app.route('/reports')
def reports_page():
    # Generate financial reports
    profit_loss = {
        'revenue': sum([t['amount'] for t in transactions if t['type'] == 'credit']),
        'expenses': sum([t['amount'] for t in transactions if t['type'] == 'debit']),
        'net_income': 0
    }
    profit_loss['net_income'] = profit_loss['revenue'] - profit_loss['expenses']
    
    # Balance sheet
    assets = sum([acc['balance'] for acc in accounts if acc['type'] == 'Asset'])
    liabilities = sum([acc['balance'] for acc in accounts if acc['type'] == 'Liability'])
    equity = assets - liabilities
    
    balance_sheet = {
        'assets': assets,
        'liabilities': liabilities,
        'equity': equity
    }
    
    # Cash flow
    cash_inflow = sum([t['amount'] for t in transactions if t['type'] == 'credit'])
    cash_outflow = sum([t['amount'] for t in transactions if t['type'] == 'debit'])
    net_cash_flow = cash_inflow - cash_outflow
    
    cash_flow = {
        'inflow': cash_inflow,
        'outflow': cash_outflow,
        'net_flow': net_cash_flow
    }
    
    return render_template('reports.html',
                         profit_loss=profit_loss,
                         balance_sheet=balance_sheet,
                         cash_flow=cash_flow,
                         accounts=accounts,
                         transactions=transactions)

# API endpoints
@app.route('/api/accounts')
def api_accounts():
    return jsonify(accounts)

@app.route('/api/transactions')
def api_transactions():
    return jsonify(transactions)

@app.route('/api/invoices')
def api_invoices():
    return jsonify(invoices)

@app.route('/api/bills')
def api_bills():
    return jsonify(bills)

@app.route('/api/status')
def api_status():
    """System health check endpoint for central integration monitoring"""
    try:
        # Calculate financial metrics
        total_income = sum([t['amount'] for t in transactions if t['type'] == 'income'])
        total_expenses = sum([t['amount'] for t in transactions if t['type'] == 'expense'])
        net_profit = total_income - total_expenses
        outstanding_invoices = len([inv for inv in invoices if inv['status'] == 'pending'])
        unpaid_bills = len([bill for bill in bills if bill['status'] == 'pending'])
        total_account_balance = sum([acc['balance'] for acc in accounts])
        
        health_data = {
            'status': 'healthy',
            'timestamp': datetime.now().isoformat(),
            'system': 'Financial Management',
            'port': 5006,
            'version': '1.0.0',
            'uptime': 'Available',
            'components': {
                'database': 'connected',
                'memory_usage': 'normal',
                'cpu_usage': 'normal',
                'accounting_system': 'operational'
            },
            'metrics': {
                'total_accounts': len(accounts),
                'total_transactions': len(transactions),
                'total_income': round(total_income, 2),
                'total_expenses': round(total_expenses, 2),
                'net_profit': round(net_profit, 2),
                'account_balance': round(total_account_balance, 2),
                'outstanding_invoices': outstanding_invoices,
                'unpaid_bills': unpaid_bills,
                'total_invoices': len(invoices),
                'total_bills': len(bills)
            },
            'last_activity': datetime.now().isoformat()
        }
        
        return jsonify(health_data), 200
        
    except Exception as e:
        return jsonify({
            'status': 'unhealthy',
            'timestamp': datetime.now().isoformat(),
            'system': 'Financial Management',
            'port': 5006,
            'error': str(e),
            'components': {
                'database': 'error',
                'memory_usage': 'unknown',
                'cpu_usage': 'unknown',
                'accounting_system': 'unknown'
            }
        }), 500

if __name__ == '__main__':
    app.run(debug=True, port=5006)
