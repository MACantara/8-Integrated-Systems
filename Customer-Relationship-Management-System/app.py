from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from datetime import datetime, timedelta
import json
import os

app = Flask(__name__)
app.secret_key = 'crm-secret-key'

# Make datetime available in templates
@app.context_processor
def inject_datetime():
    return {
        'datetime': datetime,
        'timedelta': timedelta
    }

# CRM data structures
customers = [
    {
        'id': 1, 'customer_id': 'CUST001', 'first_name': 'Alice', 'last_name': 'Johnson',
        'email': 'alice.johnson@email.com', 'phone': '555-1234',
        'address': '123 Main St, City, State 12345', 'date_of_birth': '1985-06-15',
        'customer_type': 'VIP', 'loyalty_points': 2500, 'total_spent': 5400.00,
        'registration_date': '2023-01-15', 'last_visit': '2024-12-20', 'status': 'active',
        'preferences': 'Non-smoking rooms, Late checkout'
    },
    {
        'id': 2, 'customer_id': 'CUST002', 'first_name': 'Robert', 'last_name': 'Smith',
        'email': 'robert.smith@email.com', 'phone': '555-5678',
        'address': '456 Oak Ave, City, State 12345', 'date_of_birth': '1978-03-22',
        'customer_type': 'Regular', 'loyalty_points': 850, 'total_spent': 1200.00,
        'registration_date': '2023-08-10', 'last_visit': '2024-11-15', 'status': 'active',
        'preferences': 'Ocean view, Early check-in'
    }
]

interactions = [
    {
        'id': 1, 'customer_id': 1, 'interaction_type': 'Email',
        'subject': 'Welcome to our loyalty program', 'description': 'Sent welcome email with loyalty benefits',
        'date': '2024-12-01', 'staff_member': 'Sarah Johnson', 'status': 'completed'
    },
    {
        'id': 2, 'customer_id': 1, 'interaction_type': 'Phone',
        'subject': 'Reservation inquiry', 'description': 'Customer called to inquire about weekend availability',
        'date': '2024-12-18', 'staff_member': 'Mike Davis', 'status': 'completed'
    }
]

leads = [
    {
        'id': 1, 'first_name': 'Jennifer', 'last_name': 'Wilson',
        'email': 'jennifer.wilson@email.com', 'phone': '555-9876',
        'source': 'Website', 'status': 'qualified', 'score': 85,
        'notes': 'Interested in corporate packages', 'assigned_to': 'Sales Team',
        'created_date': '2024-12-15', 'last_contact': '2024-12-20'
    }
]

campaigns = [
    {
        'id': 1, 'name': 'Holiday Special 2024', 'type': 'Email',
        'status': 'active', 'start_date': '2024-12-01', 'end_date': '2024-12-31',
        'target_audience': 'VIP Customers', 'budget': 5000.00,
        'description': 'Special holiday rates and packages for VIP customers'
    }
]

customer_types = ['Regular', 'VIP', 'Corporate', 'Group']
interaction_types = ['Email', 'Phone', 'In-Person', 'Chat', 'Social Media']
lead_sources = ['Website', 'Referral', 'Social Media', 'Advertisement', 'Walk-in']
lead_statuses = ['new', 'contacted', 'qualified', 'proposal', 'closed-won', 'closed-lost']

@app.route('/')
def index():
    total_customers = len(customers)
    active_customers = len([c for c in customers if c['status'] == 'active'])
    total_leads = len(leads)
    active_campaigns = len([c for c in campaigns if c['status'] == 'active'])
    
    return render_template('index.html',
                         total_customers=total_customers,
                         active_customers=active_customers,
                         total_leads=total_leads,
                         active_campaigns=active_campaigns)

@app.route('/customers')
def customers_page():
    return render_template('customers.html', 
                         customers=customers, 
                         customer_types=customer_types)

@app.route('/add_customer', methods=['POST'])
def add_customer():
    data = request.get_json() if request.is_json else request.form
    
    new_customer = {
        'id': len(customers) + 1,
        'customer_id': f"CUST{len(customers) + 1:03d}",
        'first_name': data.get('first_name'),
        'last_name': data.get('last_name'),
        'email': data.get('email'),
        'phone': data.get('phone'),
        'address': data.get('address', ''),
        'date_of_birth': data.get('date_of_birth', ''),
        'customer_type': data.get('customer_type', 'Regular'),
        'loyalty_points': 0,
        'total_spent': 0.00,
        'registration_date': datetime.now().strftime('%Y-%m-%d'),
        'last_visit': '',
        'status': 'active',
        'preferences': data.get('preferences', ''),
        'created_at': datetime.now().isoformat()
    }
    
    customers.append(new_customer)
    
    if request.is_json:
        return jsonify({'success': True, 'customer': new_customer})
    
    flash('Customer added successfully!', 'success')
    return redirect(url_for('customers_page'))

@app.route('/customer/<int:customer_id>')
def customer_detail(customer_id):
    customer = next((c for c in customers if c['id'] == customer_id), None)
    if not customer:
        flash('Customer not found!', 'error')
        return redirect(url_for('customers_page'))
    
    customer_interactions = [i for i in interactions if i['customer_id'] == customer_id]
    
    return render_template('customer_detail.html', 
                         customer=customer, 
                         interactions=customer_interactions,
                         interaction_types=interaction_types)

@app.route('/add_interaction', methods=['POST'])
def add_interaction():
    data = request.get_json() if request.is_json else request.form
    
    interaction = {
        'id': len(interactions) + 1,
        'customer_id': int(data.get('customer_id')),
        'interaction_type': data.get('interaction_type'),
        'subject': data.get('subject'),
        'description': data.get('description'),
        'date': data.get('date', datetime.now().strftime('%Y-%m-%d')),
        'staff_member': data.get('staff_member'),
        'status': 'completed',
        'created_at': datetime.now().isoformat()
    }
    
    interactions.append(interaction)
    
    if request.is_json:
        return jsonify({'success': True, 'interaction': interaction})
    
    flash('Interaction recorded successfully!', 'success')
    return redirect(request.referrer or url_for('customers_page'))

@app.route('/leads')
def leads_page():
    return render_template('leads.html', 
                         leads=leads, 
                         lead_sources=lead_sources,
                         lead_statuses=lead_statuses)

@app.route('/add_lead', methods=['POST'])
def add_lead():
    data = request.get_json() if request.is_json else request.form
    
    lead = {
        'id': len(leads) + 1,
        'first_name': data.get('first_name'),
        'last_name': data.get('last_name'),
        'email': data.get('email'),
        'phone': data.get('phone'),
        'source': data.get('source'),
        'status': 'new',
        'score': int(data.get('score', 50)),
        'notes': data.get('notes', ''),
        'assigned_to': data.get('assigned_to', 'Sales Team'),
        'created_date': datetime.now().strftime('%Y-%m-%d'),
        'last_contact': '',
        'created_at': datetime.now().isoformat()
    }
    
    leads.append(lead)
    
    if request.is_json:
        return jsonify({'success': True, 'lead': lead})
    
    flash('Lead added successfully!', 'success')
    return redirect(url_for('leads_page'))

@app.route('/update_lead_status/<int:lead_id>/<status>')
def update_lead_status(lead_id, status):
    lead = next((l for l in leads if l['id'] == lead_id), None)
    if lead:
        lead['status'] = status
        lead['last_contact'] = datetime.now().strftime('%Y-%m-%d')
        
        # If lead is closed-won, convert to customer
        if status == 'closed-won':
            new_customer = {
                'id': len(customers) + 1,
                'customer_id': f"CUST{len(customers) + 1:03d}",
                'first_name': lead['first_name'],
                'last_name': lead['last_name'],
                'email': lead['email'],
                'phone': lead['phone'],
                'address': '',
                'date_of_birth': '',
                'customer_type': 'Regular',
                'loyalty_points': 0,
                'total_spent': 0.00,
                'registration_date': datetime.now().strftime('%Y-%m-%d'),
                'last_visit': '',
                'status': 'active',
                'preferences': '',
                'created_at': datetime.now().isoformat()
            }
            customers.append(new_customer)
            flash('Lead converted to customer successfully!', 'success')
        else:
            flash('Lead status updated successfully!', 'success')
    else:
        flash('Lead not found!', 'error')
    
    return redirect(url_for('leads_page'))

@app.route('/campaigns')
def campaigns_page():
    return render_template('campaigns.html', campaigns=campaigns)

@app.route('/add_campaign', methods=['POST'])
def add_campaign():
    data = request.get_json() if request.is_json else request.form
    
    campaign = {
        'id': len(campaigns) + 1,
        'name': data.get('name'),
        'type': data.get('type'),
        'status': 'active',
        'start_date': data.get('start_date'),
        'end_date': data.get('end_date'),
        'target_audience': data.get('target_audience'),
        'budget': float(data.get('budget', 0)),
        'description': data.get('description', ''),
        'created_at': datetime.now().isoformat()
    }
    
    campaigns.append(campaign)
    
    if request.is_json:
        return jsonify({'success': True, 'campaign': campaign})
    
    flash('Campaign created successfully!', 'success')
    return redirect(url_for('campaigns_page'))

@app.route('/analytics')
def analytics_page():
    # Customer analytics
    vip_customers = len([c for c in customers if c['customer_type'] == 'VIP'])
    total_loyalty_points = sum([c['loyalty_points'] for c in customers])
    total_revenue = sum([c['total_spent'] for c in customers])
    
    # Lead analytics
    conversion_rate = 0
    if len(leads) > 0:
        won_leads = len([l for l in leads if l['status'] == 'closed-won'])
        conversion_rate = (won_leads / len(leads)) * 100
    
    return render_template('analytics.html',
                         vip_customers=vip_customers,
                         total_loyalty_points=total_loyalty_points,
                         total_revenue=total_revenue,
                         conversion_rate=conversion_rate,
                         customers=customers,
                         leads=leads)

# API endpoints
@app.route('/api/customers')
def api_customers():
    return jsonify(customers)

@app.route('/api/leads')
def api_leads():
    return jsonify(leads)

@app.route('/api/interactions')
def api_interactions():
    return jsonify(interactions)

@app.route('/api/campaigns')
def api_campaigns():
    return jsonify(campaigns)

@app.route('/api/status')
def api_status():
    """System health check endpoint for central integration monitoring"""
    try:
        # Check system components
        health_data = {
            'status': 'healthy',
            'timestamp': datetime.now().isoformat(),
            'system': 'Customer Relationship Management',
            'port': 5004,
            'version': '1.0.0',
            'uptime': 'Available',
            'components': {
                'database': 'connected',  # In real implementation, check actual DB
                'memory_usage': 'normal',
                'cpu_usage': 'normal'
            },
            'metrics': {
                'total_customers': len(customers),
                'active_customers': len([c for c in customers if c['status'] == 'active']),
                'total_leads': len(leads),
                'active_campaigns': len([c for c in campaigns if c['status'] == 'active']),
                'total_interactions': len(interactions)
            },
            'last_activity': datetime.now().isoformat()
        }
        
        return jsonify(health_data), 200
        
    except Exception as e:
        return jsonify({
            'status': 'unhealthy',
            'timestamp': datetime.now().isoformat(),
            'system': 'Customer Relationship Management',
            'port': 5004,
            'error': str(e),
            'components': {
                'database': 'error',
                'memory_usage': 'unknown',
                'cpu_usage': 'unknown'
            }
        }), 500

if __name__ == '__main__':
    app.run(debug=True, port=5004)
