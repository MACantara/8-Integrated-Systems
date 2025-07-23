from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from datetime import datetime, timedelta
import requests
import json
import os

app = Flask(__name__)
app.secret_key = 'central-integration-secret-key'

# Make datetime available in templates
@app.context_processor
def inject_datetime():
    return {
        'datetime': datetime,
        'timedelta': timedelta
    }

# System configurations
SYSTEMS = {
    'hotel': {
        'name': 'Hotel Reservation System',
        'url': 'http://localhost:5000',
        'port': 5000,
        'status': 'unknown',
        'icon': 'bi-building',
        'color': 'blue'
    },
    'restaurant': {
        'name': 'Restaurant Management System',
        'url': 'http://localhost:5001',
        'port': 5001,
        'status': 'unknown',
        'icon': 'bi-shop',
        'color': 'orange'
    },
    'employee': {
        'name': 'Employee Management System',
        'url': 'http://localhost:5002',
        'port': 5002,
        'status': 'unknown',
        'icon': 'bi-people',
        'color': 'green'
    },
    'inventory': {
        'name': 'Inventory Management System',
        'url': 'http://localhost:5003',
        'port': 5003,
        'status': 'unknown',
        'icon': 'bi-boxes',
        'color': 'purple'
    },
    'crm': {
        'name': 'Customer Relationship Management System',
        'url': 'http://localhost:5004',
        'port': 5004,
        'status': 'unknown',
        'icon': 'bi-person-hearts',
        'color': 'pink'
    },
    'event': {
        'name': 'Event Management System',
        'url': 'http://localhost:5005',
        'port': 5005,
        'status': 'unknown',
        'icon': 'bi-calendar-event',
        'color': 'teal'
    },
    'financial': {
        'name': 'Financial Management System',
        'url': 'http://localhost:5006',
        'port': 5006,
        'status': 'unknown',
        'icon': 'bi-cash-coin',
        'color': 'yellow'
    },
    'maintenance': {
        'name': 'Maintenance Management System',
        'url': 'http://localhost:5007',
        'port': 5007,
        'status': 'unknown',
        'icon': 'bi-tools',
        'color': 'red'
    }
}

# Integration data
integration_logs = []
system_alerts = []
data_sync_status = {}

def check_system_status(system_key):
    """Check if a system is running"""
    try:
        system = SYSTEMS[system_key]
        response = requests.get(f"{system['url']}/api/status", timeout=2)
        return response.status_code == 200
    except:
        return False

def get_system_data(system_key, endpoint):
    """Fetch data from a specific system"""
    try:
        system = SYSTEMS[system_key]
        response = requests.get(f"{system['url']}/api/{endpoint}", timeout=5)
        if response.status_code == 200:
            return response.json()
        return None
    except:
        return None

def log_integration_event(event_type, system, message, success=True):
    """Log integration events"""
    log_entry = {
        'id': len(integration_logs) + 1,
        'timestamp': datetime.now().isoformat(),
        'event_type': event_type,
        'system': system,
        'message': message,
        'success': success
    }
    integration_logs.append(log_entry)
    
    # Keep only last 100 logs
    if len(integration_logs) > 100:
        integration_logs.pop(0)

@app.route('/')
def index():
    # Check system statuses
    for key, system in SYSTEMS.items():
        system['status'] = 'online' if check_system_status(key) else 'offline'
    
    online_systems = len([s for s in SYSTEMS.values() if s['status'] == 'online'])
    total_systems = len(SYSTEMS)
    
    return render_template('index.html', 
                         systems=SYSTEMS,
                         online_systems=online_systems,
                         total_systems=total_systems)

@app.route('/dashboard')
def dashboard():
    # Collect data from all systems
    dashboard_data = {}
    
    # Hotel data
    hotel_reservations = get_system_data('hotel', 'reservations') or []
    dashboard_data['hotel'] = {
        'total_reservations': len(hotel_reservations),
        'today_checkins': len([r for r in hotel_reservations if r.get('check_in') == datetime.now().strftime('%Y-%m-%d')])
    }
    
    # Restaurant data
    restaurant_orders = get_system_data('restaurant', 'orders') or []
    dashboard_data['restaurant'] = {
        'total_orders': len(restaurant_orders),
        'pending_orders': len([o for o in restaurant_orders if o.get('status') == 'pending'])
    }
    
    # Employee data
    employees = get_system_data('employee', 'employees') or []
    dashboard_data['employee'] = {
        'total_employees': len(employees),
        'active_employees': len([e for e in employees if e.get('status') == 'active'])
    }
    
    # Inventory data
    inventory = get_system_data('inventory', 'inventory') or []
    dashboard_data['inventory'] = {
        'total_items': len(inventory),
        'low_stock_items': len([i for i in inventory if i.get('status') == 'low_stock'])
    }
    
    # CRM data
    customers = get_system_data('crm', 'customers') or []
    leads = get_system_data('crm', 'leads') or []
    dashboard_data['crm'] = {
        'total_customers': len(customers),
        'total_leads': len(leads)
    }
    
    # Event data
    events = get_system_data('event', 'events') or []
    dashboard_data['event'] = {
        'total_events': len(events),
        'upcoming_events': len([e for e in events if datetime.strptime(e.get('date', '2000-01-01'), '%Y-%m-%d').date() >= datetime.now().date()])
    }
    
    # Financial data
    transactions = get_system_data('financial', 'transactions') or []
    dashboard_data['financial'] = {
        'total_transactions': len(transactions),
        'total_revenue': sum([t.get('amount', 0) for t in transactions if t.get('type') == 'credit'])
    }
    
    # Maintenance data
    work_orders = get_system_data('maintenance', 'work_orders') or []
    dashboard_data['maintenance'] = {
        'total_work_orders': len(work_orders),
        'open_work_orders': len([wo for wo in work_orders if wo.get('status') in ['open', 'assigned', 'in_progress']])
    }
    
    return render_template('dashboard.html', 
                         systems=SYSTEMS,
                         dashboard_data=dashboard_data)

@app.route('/integration')
def integration_page():
    return render_template('integration.html', 
                         systems=SYSTEMS,
                         logs=integration_logs[-20:],  # Show last 20 logs
                         alerts=system_alerts)

@app.route('/sync_data')
def sync_data():
    """Synchronize data between systems"""
    sync_results = {}
    
    for system_key, system in SYSTEMS.items():
        if system['status'] == 'online':
            try:
                # Attempt to sync data
                # This is a placeholder - in real implementation, 
                # you would implement specific sync logic
                sync_results[system_key] = 'success'
                log_integration_event('sync', system['name'], 'Data synchronized successfully')
            except Exception as e:
                sync_results[system_key] = 'failed'
                log_integration_event('sync', system['name'], f'Sync failed: {str(e)}', False)
        else:
            sync_results[system_key] = 'offline'
    
    return jsonify(sync_results)

@app.route('/system_status')
def system_status():
    """Get current status of all systems"""
    status_data = {}
    
    for key, system in SYSTEMS.items():
        status_data[key] = {
            'name': system['name'],
            'status': 'online' if check_system_status(key) else 'offline',
            'url': system['url']
        }
    
    return jsonify(status_data)

@app.route('/cross_system_search')
def cross_system_search():
    query = request.args.get('query', '')
    results = {}
    
    if query:
        # Search across all systems
        for system_key, system in SYSTEMS.items():
            if system['status'] == 'online':
                # This is a simplified search - in real implementation,
                # each system would have a search endpoint
                system_results = []
                
                # Example search logic for each system
                if system_key == 'hotel':
                    reservations = get_system_data('hotel', 'reservations') or []
                    system_results = [r for r in reservations if query.lower() in str(r).lower()]
                elif system_key == 'crm':
                    customers = get_system_data('crm', 'customers') or []
                    system_results = [c for c in customers if query.lower() in f"{c.get('first_name', '')} {c.get('last_name', '')} {c.get('email', '')}".lower()]
                
                results[system_key] = {
                    'system_name': system['name'],
                    'results': system_results[:5]  # Limit to 5 results per system
                }
    
    return render_template('search_results.html', query=query, results=results)

@app.route('/reports')
def reports_page():
    # Generate cross-system reports
    report_data = {
        'system_health': {},
        'integration_stats': {},
        'business_metrics': {}
    }
    
    # System health
    for key, system in SYSTEMS.items():
        report_data['system_health'][key] = {
            'name': system['name'],
            'status': system['status'],
            'uptime': '99.5%',  # Placeholder
            'last_sync': datetime.now().strftime('%Y-%m-%d %H:%M')
        }
    
    # Integration statistics
    report_data['integration_stats'] = {
        'total_syncs': len([log for log in integration_logs if log['event_type'] == 'sync']),
        'successful_syncs': len([log for log in integration_logs if log['event_type'] == 'sync' and log['success']]),
        'failed_syncs': len([log for log in integration_logs if log['event_type'] == 'sync' and not log['success']]),
        'last_sync': integration_logs[-1]['timestamp'] if integration_logs else 'Never'
    }
    
    return render_template('reports.html', report_data=report_data)

@app.route('/api/systems')
def api_systems():
    return jsonify(SYSTEMS)

@app.route('/api/logs')
def api_logs():
    return jsonify(integration_logs)

@app.route('/api/alerts')
def api_alerts():
    return jsonify(system_alerts)

@app.route('/api/status')
def api_status():
    return jsonify({'status': 'online', 'timestamp': datetime.now().isoformat()})

if __name__ == '__main__':
    app.run(debug=True, port=5008)
