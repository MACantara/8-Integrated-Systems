from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from datetime import datetime, timedelta
import json
import os

app = Flask(__name__)
app.secret_key = 'restaurant-secret-key'

# Make datetime available in templates
@app.context_processor
def inject_datetime():
    return {
        'datetime': datetime,
        'timedelta': timedelta
    }

# Restaurant data structures
menu_items = [
    {'id': 1, 'name': 'Grilled Salmon', 'category': 'Main Course', 'price': 28.99, 'description': 'Fresh Atlantic salmon with herbs', 'available': True},
    {'id': 2, 'name': 'Caesar Salad', 'category': 'Appetizer', 'price': 12.99, 'description': 'Classic Caesar with croutons and parmesan', 'available': True},
    {'id': 3, 'name': 'Beef Tenderloin', 'category': 'Main Course', 'price': 34.99, 'description': 'Prime cut with seasonal vegetables', 'available': True},
    {'id': 4, 'name': 'Chocolate Mousse', 'category': 'Dessert', 'price': 8.99, 'description': 'Rich chocolate mousse with berries', 'available': True},
    {'id': 5, 'name': 'Wine Selection', 'category': 'Beverage', 'price': 15.99, 'description': 'House wine selection', 'available': True}
]

tables = [
    {'id': 1, 'capacity': 2, 'location': 'Window Side', 'status': 'available'},
    {'id': 2, 'capacity': 4, 'location': 'Center', 'status': 'available'},
    {'id': 3, 'capacity': 6, 'location': 'Private Dining', 'status': 'available'},
    {'id': 4, 'capacity': 8, 'location': 'VIP Section', 'status': 'available'}
]

reservations = []
orders = []

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/menu')
def menu():
    categories = list(set([item['category'] for item in menu_items]))
    return render_template('menu.html', menu_items=menu_items, categories=categories)

@app.route('/reservations')
def reservations_page():
    return render_template('reservations.html', tables=tables)

@app.route('/make_reservation', methods=['POST'])
def make_reservation():
    data = request.get_json() if request.is_json else request.form
    
    reservation = {
        'id': len(reservations) + 1,
        'customer_name': data.get('customer_name'),
        'email': data.get('email'),
        'phone': data.get('phone'),
        'table_id': int(data.get('table_id')),
        'date': data.get('date'),
        'time': data.get('time'),
        'party_size': int(data.get('party_size')),
        'special_requests': data.get('special_requests', ''),
        'status': 'confirmed',
        'created_at': datetime.now().isoformat()
    }
    
    reservations.append(reservation)
    
    if request.is_json:
        return jsonify({'success': True, 'reservation': reservation})
    
    flash('Reservation confirmed successfully!', 'success')
    return redirect(url_for('reservations_page'))

@app.route('/orders')
def orders_page():
    return render_template('orders.html', menu_items=menu_items, tables=tables)

@app.route('/place_order', methods=['POST'])
def place_order():
    data = request.get_json() if request.is_json else request.form
    
    order = {
        'id': len(orders) + 1,
        'table_id': int(data.get('table_id')),
        'items': json.loads(data.get('items', '[]')),
        'total_amount': float(data.get('total_amount', 0)),
        'status': 'pending',
        'order_time': datetime.now().isoformat(),
        'special_instructions': data.get('special_instructions', '')
    }
    
    orders.append(order)
    
    if request.is_json:
        return jsonify({'success': True, 'order': order})
    
    flash('Order placed successfully!', 'success')
    return redirect(url_for('orders_page'))

@app.route('/kitchen')
def kitchen():
    pending_orders = [order for order in orders if order['status'] in ['pending', 'preparing']]
    return render_template('kitchen.html', orders=pending_orders, menu_items=menu_items)

@app.route('/update_order_status/<int:order_id>/<status>')
def update_order_status(order_id, status):
    for order in orders:
        if order['id'] == order_id:
            order['status'] = status
            if status == 'completed':
                order['completed_time'] = datetime.now().isoformat()
            break
    
    return redirect(url_for('kitchen'))

@app.route('/api/menu')
def api_menu():
    return jsonify(menu_items)

@app.route('/api/reservations')
def api_reservations():
    return jsonify(reservations)

@app.route('/api/orders')
def api_orders():
    return jsonify(orders)

@app.route('/api/status')
def api_status():
    """System health check endpoint for central integration monitoring"""
    try:
        # Calculate restaurant metrics
        pending_orders = len([o for o in orders if o['status'] == 'pending'])
        completed_orders = len([o for o in orders if o['status'] == 'completed'])
        available_tables = len([t for t in tables if t['status'] == 'available'])
        total_revenue = sum([o['total_amount'] for o in orders if o['status'] == 'completed'])
        
        health_data = {
            'status': 'healthy',
            'timestamp': datetime.now().isoformat(),
            'system': 'Restaurant Management',
            'port': 5001,
            'version': '1.0.0',
            'uptime': 'Available',
            'components': {
                'database': 'connected',
                'memory_usage': 'normal',
                'cpu_usage': 'normal',
                'kitchen_status': 'operational'
            },
            'metrics': {
                'total_menu_items': len(menu_items),
                'available_menu_items': len([m for m in menu_items if m['available']]),
                'total_tables': len(tables),
                'available_tables': available_tables,
                'total_reservations': len(reservations),
                'pending_orders': pending_orders,
                'completed_orders': completed_orders,
                'total_revenue': round(total_revenue, 2)
            },
            'last_activity': datetime.now().isoformat()
        }
        
        return jsonify(health_data), 200
        
    except Exception as e:
        return jsonify({
            'status': 'unhealthy',
            'timestamp': datetime.now().isoformat(),
            'system': 'Restaurant Management',
            'port': 5001,
            'error': str(e),
            'components': {
                'database': 'error',
                'memory_usage': 'unknown',
                'cpu_usage': 'unknown',
                'kitchen_status': 'unknown'
            }
        }), 500

if __name__ == '__main__':
    app.run(debug=True, port=5001)
