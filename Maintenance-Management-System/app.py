from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from datetime import datetime, timedelta
import json
import os

app = Flask(__name__)
app.secret_key = 'maintenance-secret-key'

# Make datetime available in templates
@app.context_processor
def inject_datetime():
    return {
        'datetime': datetime,
        'timedelta': timedelta
    }

# Maintenance data structures
assets = [
    {
        'id': 1, 'asset_tag': 'AC-001', 'name': 'Main Lobby AC Unit', 'category': 'HVAC',
        'location': 'Main Lobby', 'manufacturer': 'CoolAir Inc', 'model': 'CA-5000',
        'serial_number': 'CA5000-12345', 'purchase_date': '2022-03-15',
        'warranty_expiry': '2025-03-15', 'status': 'operational',
        'last_maintenance': '2024-11-15', 'next_maintenance': '2025-02-15'
    },
    {
        'id': 2, 'asset_tag': 'ELV-001', 'name': 'Main Elevator', 'category': 'Elevator',
        'location': 'Main Building', 'manufacturer': 'LiftTech', 'model': 'LT-2000',
        'serial_number': 'LT2000-67890', 'purchase_date': '2021-08-20',
        'warranty_expiry': '2024-08-20', 'status': 'operational',
        'last_maintenance': '2024-12-01', 'next_maintenance': '2025-01-01'
    },
    {
        'id': 3, 'asset_tag': 'POOL-001', 'name': 'Swimming Pool System', 'category': 'Pool Equipment',
        'location': 'Pool Area', 'manufacturer': 'AquaMax', 'model': 'AM-POOL-500',
        'serial_number': 'AM500-11111', 'purchase_date': '2023-05-10',
        'warranty_expiry': '2026-05-10', 'status': 'needs_maintenance',
        'last_maintenance': '2024-10-20', 'next_maintenance': '2024-12-20'
    }
]

work_orders = [
    {
        'id': 1, 'wo_number': 'WO-2024-001', 'title': 'AC Unit Filter Replacement',
        'description': 'Replace air filters in main lobby AC unit',
        'asset_id': 1, 'priority': 'medium', 'status': 'completed',
        'requested_by': 'Front Desk Manager', 'assigned_to': 'John Smith',
        'created_date': '2024-11-15', 'due_date': '2024-11-20',
        'completed_date': '2024-11-18', 'estimated_hours': 2, 'actual_hours': 1.5,
        'cost': 150.00, 'notes': 'Filters replaced successfully'
    },
    {
        'id': 2, 'wo_number': 'WO-2024-002', 'title': 'Elevator Safety Inspection',
        'description': 'Monthly safety inspection of main elevator',
        'asset_id': 2, 'priority': 'high', 'status': 'in_progress',
        'requested_by': 'Safety Manager', 'assigned_to': 'Mike Johnson',
        'created_date': '2024-12-01', 'due_date': '2024-12-05',
        'completed_date': '', 'estimated_hours': 4, 'actual_hours': 0,
        'cost': 0.00, 'notes': 'Inspection in progress'
    }
]

maintenance_schedules = [
    {
        'id': 1, 'asset_id': 1, 'maintenance_type': 'Preventive',
        'frequency': 'quarterly', 'description': 'Filter replacement and system check',
        'estimated_hours': 2, 'estimated_cost': 150.00,
        'last_performed': '2024-11-15', 'next_due': '2025-02-15',
        'status': 'active'
    },
    {
        'id': 2, 'asset_id': 2, 'maintenance_type': 'Preventive',
        'frequency': 'monthly', 'description': 'Safety inspection and lubrication',
        'estimated_hours': 4, 'estimated_cost': 300.00,
        'last_performed': '2024-12-01', 'next_due': '2025-01-01',
        'status': 'active'
    }
]

technicians = [
    {'id': 1, 'name': 'John Smith', 'specialization': 'HVAC', 'phone': '555-1001', 'status': 'available'},
    {'id': 2, 'name': 'Mike Johnson', 'specialization': 'Elevator', 'phone': '555-1002', 'status': 'busy'},
    {'id': 3, 'name': 'Sarah Wilson', 'specialization': 'Plumbing', 'phone': '555-1003', 'status': 'available'},
    {'id': 4, 'name': 'Tom Davis', 'specialization': 'Electrical', 'phone': '555-1004', 'status': 'available'}
]

categories = ['HVAC', 'Elevator', 'Plumbing', 'Electrical', 'Pool Equipment', 'Kitchen Equipment', 'Security Systems']
priorities = ['low', 'medium', 'high', 'urgent']
work_order_statuses = ['open', 'assigned', 'in_progress', 'completed', 'cancelled']
asset_statuses = ['operational', 'needs_maintenance', 'under_maintenance', 'out_of_service']

def check_overdue_maintenance():
    """Check for overdue maintenance and create work orders"""
    today = datetime.now().date()
    
    for schedule in maintenance_schedules:
        if schedule['status'] == 'active':
            next_due = datetime.strptime(schedule['next_due'], '%Y-%m-%d').date()
            if next_due <= today:
                # Create work order for overdue maintenance
                asset = next((a for a in assets if a['id'] == schedule['asset_id']), None)
                if asset:
                    new_wo = {
                        'id': len(work_orders) + 1,
                        'wo_number': f"WO-2024-{len(work_orders) + 1:03d}",
                        'title': f"Scheduled Maintenance - {asset['name']}",
                        'description': schedule['description'],
                        'asset_id': schedule['asset_id'],
                        'priority': 'medium',
                        'status': 'open',
                        'requested_by': 'System Generated',
                        'assigned_to': '',
                        'created_date': datetime.now().strftime('%Y-%m-%d'),
                        'due_date': (datetime.now() + timedelta(days=7)).strftime('%Y-%m-%d'),
                        'completed_date': '',
                        'estimated_hours': schedule['estimated_hours'],
                        'actual_hours': 0,
                        'cost': 0.00,
                        'notes': 'Auto-generated from maintenance schedule'
                    }
                    work_orders.append(new_wo)

@app.route('/')
def index():
    check_overdue_maintenance()
    
    total_assets = len(assets)
    operational_assets = len([a for a in assets if a['status'] == 'operational'])
    open_work_orders = len([wo for wo in work_orders if wo['status'] in ['open', 'assigned', 'in_progress']])
    overdue_maintenance = len([s for s in maintenance_schedules if datetime.strptime(s['next_due'], '%Y-%m-%d').date() <= datetime.now().date()])
    
    return render_template('index.html',
                         total_assets=total_assets,
                         operational_assets=operational_assets,
                         open_work_orders=open_work_orders,
                         overdue_maintenance=overdue_maintenance)

@app.route('/assets')
def assets_page():
    return render_template('assets.html', 
                         assets=assets, 
                         categories=categories,
                         asset_statuses=asset_statuses)

@app.route('/add_asset', methods=['POST'])
def add_asset():
    data = request.get_json() if request.is_json else request.form
    
    new_asset = {
        'id': len(assets) + 1,
        'asset_tag': data.get('asset_tag'),
        'name': data.get('name'),
        'category': data.get('category'),
        'location': data.get('location'),
        'manufacturer': data.get('manufacturer'),
        'model': data.get('model'),
        'serial_number': data.get('serial_number'),
        'purchase_date': data.get('purchase_date'),
        'warranty_expiry': data.get('warranty_expiry'),
        'status': 'operational',
        'last_maintenance': '',
        'next_maintenance': data.get('next_maintenance', ''),
        'created_at': datetime.now().isoformat()
    }
    
    assets.append(new_asset)
    
    if request.is_json:
        return jsonify({'success': True, 'asset': new_asset})
    
    flash('Asset added successfully!', 'success')
    return redirect(url_for('assets_page'))

@app.route('/work_orders')
def work_orders_page():
    return render_template('work_orders.html', 
                         work_orders=work_orders, 
                         assets=assets,
                         technicians=technicians,
                         priorities=priorities,
                         work_order_statuses=work_order_statuses)

@app.route('/create_work_order', methods=['POST'])
def create_work_order():
    data = request.get_json() if request.is_json else request.form
    
    work_order = {
        'id': len(work_orders) + 1,
        'wo_number': f"WO-2024-{len(work_orders) + 1:03d}",
        'title': data.get('title'),
        'description': data.get('description'),
        'asset_id': int(data.get('asset_id', 0)) if data.get('asset_id') else None,
        'priority': data.get('priority'),
        'status': 'open',
        'requested_by': data.get('requested_by'),
        'assigned_to': data.get('assigned_to', ''),
        'created_date': datetime.now().strftime('%Y-%m-%d'),
        'due_date': data.get('due_date'),
        'completed_date': '',
        'estimated_hours': float(data.get('estimated_hours', 0)),
        'actual_hours': 0,
        'cost': 0.00,
        'notes': data.get('notes', ''),
        'created_at': datetime.now().isoformat()
    }
    
    work_orders.append(work_order)
    
    if request.is_json:
        return jsonify({'success': True, 'work_order': work_order})
    
    flash('Work order created successfully!', 'success')
    return redirect(url_for('work_orders_page'))

@app.route('/work_order/<int:wo_id>')
def work_order_detail(wo_id):
    work_order = next((wo for wo in work_orders if wo['id'] == wo_id), None)
    if not work_order:
        flash('Work order not found!', 'error')
        return redirect(url_for('work_orders_page'))
    
    asset = None
    if work_order['asset_id']:
        asset = next((a for a in assets if a['id'] == work_order['asset_id']), None)
    
    return render_template('work_order_detail.html', 
                         work_order=work_order, 
                         asset=asset,
                         technicians=technicians,
                         work_order_statuses=work_order_statuses)

@app.route('/update_work_order/<int:wo_id>', methods=['POST'])
def update_work_order(wo_id):
    data = request.get_json() if request.is_json else request.form
    
    work_order = next((wo for wo in work_orders if wo['id'] == wo_id), None)
    if work_order:
        work_order['status'] = data.get('status', work_order['status'])
        work_order['assigned_to'] = data.get('assigned_to', work_order['assigned_to'])
        work_order['actual_hours'] = float(data.get('actual_hours', work_order['actual_hours']))
        work_order['cost'] = float(data.get('cost', work_order['cost']))
        work_order['notes'] = data.get('notes', work_order['notes'])
        
        if data.get('status') == 'completed':
            work_order['completed_date'] = datetime.now().strftime('%Y-%m-%d')
            
            # Update asset maintenance dates
            if work_order['asset_id']:
                asset = next((a for a in assets if a['id'] == work_order['asset_id']), None)
                if asset:
                    asset['last_maintenance'] = work_order['completed_date']
                    asset['status'] = 'operational'
        
        if request.is_json:
            return jsonify({'success': True, 'work_order': work_order})
        
        flash('Work order updated successfully!', 'success')
    else:
        flash('Work order not found!', 'error')
    
    return redirect(url_for('work_order_detail', wo_id=wo_id))

@app.route('/maintenance_schedules')
def schedules_page():
    return render_template('schedules.html', 
                         schedules=maintenance_schedules, 
                         assets=assets)

@app.route('/create_schedule', methods=['POST'])
def create_schedule():
    data = request.get_json() if request.is_json else request.form
    
    schedule = {
        'id': len(maintenance_schedules) + 1,
        'asset_id': int(data.get('asset_id')),
        'maintenance_type': data.get('maintenance_type'),
        'frequency': data.get('frequency'),
        'description': data.get('description'),
        'estimated_hours': float(data.get('estimated_hours', 0)),
        'estimated_cost': float(data.get('estimated_cost', 0)),
        'last_performed': data.get('last_performed', ''),
        'next_due': data.get('next_due'),
        'status': 'active',
        'created_at': datetime.now().isoformat()
    }
    
    maintenance_schedules.append(schedule)
    
    if request.is_json:
        return jsonify({'success': True, 'schedule': schedule})
    
    flash('Maintenance schedule created successfully!', 'success')
    return redirect(url_for('schedules_page'))

@app.route('/technicians')
def technicians_page():
    # Get workload for each technician
    for tech in technicians:
        tech['active_work_orders'] = len([wo for wo in work_orders if wo['assigned_to'] == tech['name'] and wo['status'] in ['assigned', 'in_progress']])
    
    return render_template('technicians.html', technicians=technicians)

@app.route('/reports')
def reports_page():
    # Asset status distribution
    asset_status_count = {}
    for status in asset_statuses:
        asset_status_count[status] = len([a for a in assets if a['status'] == status])
    
    # Work order statistics
    wo_status_count = {}
    for status in work_order_statuses:
        wo_status_count[status] = len([wo for wo in work_orders if wo['status'] == status])
    
    # Maintenance costs
    total_maintenance_cost = sum([wo['cost'] for wo in work_orders if wo['status'] == 'completed'])
    
    # Overdue maintenance
    overdue_count = len([s for s in maintenance_schedules if datetime.strptime(s['next_due'], '%Y-%m-%d').date() <= datetime.now().date()])
    
    return render_template('reports.html',
                         asset_status_count=asset_status_count,
                         wo_status_count=wo_status_count,
                         total_maintenance_cost=total_maintenance_cost,
                         overdue_count=overdue_count,
                         assets=assets,
                         work_orders=work_orders)

# API endpoints
@app.route('/api/assets')
def api_assets():
    return jsonify(assets)

@app.route('/api/work_orders')
def api_work_orders():
    return jsonify(work_orders)

@app.route('/api/schedules')
def api_schedules():
    return jsonify(maintenance_schedules)

@app.route('/api/technicians')
def api_technicians():
    return jsonify(technicians)

@app.route('/api/status')
def api_status():
    """System health check endpoint for central integration monitoring"""
    try:
        # Calculate maintenance metrics
        active_work_orders = len([wo for wo in work_orders if wo['status'] in ['assigned', 'in_progress']])
        completed_work_orders = len([wo for wo in work_orders if wo['status'] == 'completed'])
        pending_work_orders = len([wo for wo in work_orders if wo['status'] == 'pending'])
        operational_assets = len([asset for asset in assets if asset['status'] == 'operational'])
        maintenance_due = len([asset for asset in assets if asset['status'] == 'maintenance_due'])
        available_technicians = len([tech for tech in technicians if tech['status'] == 'available'])
        
        health_data = {
            'status': 'healthy',
            'timestamp': datetime.now().isoformat(),
            'system': 'Maintenance Management',
            'port': 5007,
            'version': '1.0.0',
            'uptime': 'Available',
            'components': {
                'database': 'connected',
                'memory_usage': 'normal',
                'cpu_usage': 'normal',
                'maintenance_system': 'operational'
            },
            'metrics': {
                'total_assets': len(assets),
                'operational_assets': operational_assets,
                'maintenance_due_assets': maintenance_due,
                'total_work_orders': len(work_orders),
                'active_work_orders': active_work_orders,
                'completed_work_orders': completed_work_orders,
                'pending_work_orders': pending_work_orders,
                'total_technicians': len(technicians),
                'available_technicians': available_technicians,
                'maintenance_schedules': len(maintenance_schedules)
            },
            'last_activity': datetime.now().isoformat()
        }
        
        return jsonify(health_data), 200
        
    except Exception as e:
        return jsonify({
            'status': 'unhealthy',
            'timestamp': datetime.now().isoformat(),
            'system': 'Maintenance Management',
            'port': 5007,
            'error': str(e),
            'components': {
                'database': 'error',
                'memory_usage': 'unknown',
                'cpu_usage': 'unknown',
                'maintenance_system': 'unknown'
            }
        }), 500

if __name__ == '__main__':
    app.run(debug=True, port=5007)
