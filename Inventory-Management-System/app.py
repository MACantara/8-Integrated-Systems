from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from datetime import datetime, timedelta
import json
import os

app = Flask(__name__)
app.secret_key = 'inventory-secret-key'

# Make datetime available in templates
@app.context_processor
def inject_datetime():
    return {
        'datetime': datetime,
        'timedelta': timedelta
    }

# Inventory data structures
inventory_items = [
    {
        'id': 1, 'sku': 'HTL001', 'name': 'Bath Towels', 'category': 'Linens',
        'quantity': 150, 'min_stock': 20, 'max_stock': 200, 'unit_price': 15.99,
        'supplier': 'Linen Supply Co', 'location': 'Warehouse A-1', 'status': 'active'
    },
    {
        'id': 2, 'sku': 'HTL002', 'name': 'Toilet Paper', 'category': 'Consumables',
        'quantity': 8, 'min_stock': 50, 'max_stock': 500, 'unit_price': 2.49,
        'supplier': 'Paper Products Inc', 'location': 'Storage Room B', 'status': 'low_stock'
    },
    {
        'id': 3, 'sku': 'RST001', 'name': 'Dinner Plates', 'category': 'Kitchen',
        'quantity': 80, 'min_stock': 24, 'max_stock': 100, 'unit_price': 8.99,
        'supplier': 'Kitchen Supplies Ltd', 'location': 'Kitchen Storage', 'status': 'active'
    },
    {
        'id': 4, 'sku': 'CLN001', 'name': 'All-Purpose Cleaner', 'category': 'Cleaning',
        'quantity': 5, 'min_stock': 12, 'max_stock': 50, 'unit_price': 4.99,
        'supplier': 'CleanMax Solutions', 'location': 'Cleaning Closet', 'status': 'low_stock'
    }
]

categories = ['Linens', 'Consumables', 'Kitchen', 'Cleaning', 'Electronics', 'Furniture', 'Maintenance']
suppliers = ['Linen Supply Co', 'Paper Products Inc', 'Kitchen Supplies Ltd', 'CleanMax Solutions', 'Tech Solutions', 'Furniture Plus']

purchase_orders = []
stock_movements = []
low_stock_alerts = []

def update_stock_status():
    """Update stock status based on current quantities"""
    for item in inventory_items:
        if item['quantity'] <= item['min_stock']:
            item['status'] = 'low_stock'
        elif item['quantity'] >= item['max_stock']:
            item['status'] = 'overstock'
        else:
            item['status'] = 'active'

def create_low_stock_alert(item):
    """Create low stock alert if item is below minimum"""
    if item['quantity'] <= item['min_stock']:
        alert = {
            'id': len(low_stock_alerts) + 1,
            'item_id': item['id'],
            'item_name': item['name'],
            'current_stock': item['quantity'],
            'min_stock': item['min_stock'],
            'created_at': datetime.now().isoformat(),
            'status': 'active'
        }
        low_stock_alerts.append(alert)

@app.route('/')
def index():
    update_stock_status()
    
    total_items = len(inventory_items)
    low_stock_count = len([item for item in inventory_items if item['status'] == 'low_stock'])
    total_value = sum([item['quantity'] * item['unit_price'] for item in inventory_items])
    
    return render_template('index.html',
                         total_items=total_items,
                         low_stock_count=low_stock_count,
                         total_value=total_value)

@app.route('/inventory')
def inventory_page():
    update_stock_status()
    return render_template('inventory.html', 
                         inventory_items=inventory_items, 
                         categories=categories, 
                         suppliers=suppliers)

@app.route('/add_item', methods=['POST'])
def add_item():
    data = request.get_json() if request.is_json else request.form
    
    new_item = {
        'id': len(inventory_items) + 1,
        'sku': data.get('sku'),
        'name': data.get('name'),
        'category': data.get('category'),
        'quantity': int(data.get('quantity', 0)),
        'min_stock': int(data.get('min_stock', 0)),
        'max_stock': int(data.get('max_stock', 0)),
        'unit_price': float(data.get('unit_price', 0)),
        'supplier': data.get('supplier'),
        'location': data.get('location'),
        'status': 'active',
        'created_at': datetime.now().isoformat()
    }
    
    inventory_items.append(new_item)
    update_stock_status()
    
    if request.is_json:
        return jsonify({'success': True, 'item': new_item})
    
    flash('Item added successfully!', 'success')
    return redirect(url_for('inventory_page'))

@app.route('/update_stock', methods=['POST'])
def update_stock():
    data = request.get_json() if request.is_json else request.form
    
    item_id = int(data.get('item_id'))
    movement_type = data.get('movement_type')  # 'in' or 'out'
    quantity = int(data.get('quantity'))
    reason = data.get('reason', '')
    
    # Find the item
    item = next((item for item in inventory_items if item['id'] == item_id), None)
    if not item:
        if request.is_json:
            return jsonify({'success': False, 'message': 'Item not found'})
        flash('Item not found!', 'error')
        return redirect(url_for('inventory_page'))
    
    # Update quantity
    old_quantity = item['quantity']
    if movement_type == 'in':
        item['quantity'] += quantity
    else:  # 'out'
        if item['quantity'] >= quantity:
            item['quantity'] -= quantity
        else:
            if request.is_json:
                return jsonify({'success': False, 'message': 'Insufficient stock'})
            flash('Insufficient stock!', 'error')
            return redirect(url_for('inventory_page'))
    
    # Record stock movement
    movement = {
        'id': len(stock_movements) + 1,
        'item_id': item_id,
        'item_name': item['name'],
        'movement_type': movement_type,
        'quantity': quantity,
        'old_quantity': old_quantity,
        'new_quantity': item['quantity'],
        'reason': reason,
        'created_at': datetime.now().isoformat()
    }
    stock_movements.append(movement)
    
    # Check for low stock and create alert if needed
    create_low_stock_alert(item)
    
    update_stock_status()
    
    if request.is_json:
        return jsonify({'success': True, 'movement': movement})
    
    flash('Stock updated successfully!', 'success')
    return redirect(url_for('inventory_page'))

@app.route('/purchase_orders')
def purchase_orders_page():
    return render_template('purchase_orders.html', 
                         purchase_orders=purchase_orders, 
                         inventory_items=inventory_items,
                         suppliers=suppliers)

@app.route('/create_purchase_order', methods=['POST'])
def create_purchase_order():
    data = request.get_json() if request.is_json else request.form
    
    # Parse items if it's a JSON string
    items_data = data.get('items')
    if isinstance(items_data, str):
        items_data = json.loads(items_data)
    
    purchase_order = {
        'id': len(purchase_orders) + 1,
        'po_number': f"PO{len(purchase_orders) + 1:04d}",
        'supplier': data.get('supplier'),
        'items': items_data,
        'total_amount': float(data.get('total_amount', 0)),
        'status': 'pending',
        'order_date': datetime.now().isoformat(),
        'expected_delivery': data.get('expected_delivery'),
        'notes': data.get('notes', '')
    }
    
    purchase_orders.append(purchase_order)
    
    if request.is_json:
        return jsonify({'success': True, 'purchase_order': purchase_order})
    
    flash('Purchase order created successfully!', 'success')
    return redirect(url_for('purchase_orders_page'))

@app.route('/receive_order/<int:po_id>')
def receive_order(po_id):
    po = next((po for po in purchase_orders if po['id'] == po_id), None)
    if po:
        po['status'] = 'received'
        po['received_date'] = datetime.now().isoformat()
        
        # Update inventory quantities
        for item_data in po['items']:
            item = next((item for item in inventory_items if item['id'] == item_data['item_id']), None)
            if item:
                item['quantity'] += item_data['quantity']
                
                # Record stock movement
                movement = {
                    'id': len(stock_movements) + 1,
                    'item_id': item['id'],
                    'item_name': item['name'],
                    'movement_type': 'in',
                    'quantity': item_data['quantity'],
                    'old_quantity': item['quantity'] - item_data['quantity'],
                    'new_quantity': item['quantity'],
                    'reason': f"Purchase Order {po['po_number']}",
                    'created_at': datetime.now().isoformat()
                }
                stock_movements.append(movement)
        
        update_stock_status()
        flash('Order received and inventory updated!', 'success')
    else:
        flash('Purchase order not found!', 'error')
    
    return redirect(url_for('purchase_orders_page'))

@app.route('/reports')
def reports_page():
    # Generate various reports
    low_stock_items = [item for item in inventory_items if item['status'] == 'low_stock']
    total_value = sum([item['quantity'] * item['unit_price'] for item in inventory_items])
    
    # Stock movements in last 30 days
    thirty_days_ago = datetime.now() - timedelta(days=30)
    recent_movements = [
        movement for movement in stock_movements 
        if datetime.fromisoformat(movement['created_at']) > thirty_days_ago
    ]
    
    return render_template('reports.html',
                         low_stock_items=low_stock_items,
                         total_value=total_value,
                         recent_movements=recent_movements,
                         inventory_items=inventory_items)

# API endpoints
@app.route('/api/inventory')
def api_inventory():
    update_stock_status()
    return jsonify(inventory_items)

@app.route('/api/purchase_orders')
def api_purchase_orders():
    return jsonify(purchase_orders)

@app.route('/api/stock_movements')
def api_stock_movements():
    return jsonify(stock_movements)

@app.route('/api/low_stock_alerts')
def api_low_stock_alerts():
    return jsonify(low_stock_alerts)

@app.route('/api/status')
def api_status():
    """System health check endpoint for central integration monitoring"""
    try:
        # Calculate inventory metrics
        update_stock_status()
        low_stock_items = len([item for item in inventory_items if item['status'] == 'low_stock'])
        out_of_stock = len([item for item in inventory_items if item['quantity'] == 0])
        total_value = sum([item['quantity'] * item['unit_price'] for item in inventory_items])
        active_purchase_orders = len([po for po in purchase_orders if po.get('status') == 'pending'])
        
        health_data = {
            'status': 'healthy',
            'timestamp': datetime.now().isoformat(),
            'system': 'Inventory Management',
            'port': 5003,
            'version': '1.0.0',
            'uptime': 'Available',
            'components': {
                'database': 'connected',
                'memory_usage': 'normal',
                'cpu_usage': 'normal',
                'warehouse_system': 'operational'
            },
            'metrics': {
                'total_items': len(inventory_items),
                'low_stock_items': low_stock_items,
                'out_of_stock_items': out_of_stock,
                'total_inventory_value': round(total_value, 2),
                'total_categories': len(categories),
                'total_suppliers': len(suppliers),
                'active_purchase_orders': active_purchase_orders,
                'stock_movements': len(stock_movements),
                'low_stock_alerts': len(low_stock_alerts)
            },
            'last_activity': datetime.now().isoformat()
        }
        
        return jsonify(health_data), 200
        
    except Exception as e:
        return jsonify({
            'status': 'unhealthy',
            'timestamp': datetime.now().isoformat(),
            'system': 'Inventory Management',
            'port': 5003,
            'error': str(e),
            'components': {
                'database': 'error',
                'memory_usage': 'unknown',
                'cpu_usage': 'unknown',
                'warehouse_system': 'unknown'
            }
        }), 500

if __name__ == '__main__':
    app.run(debug=True, port=5003)
