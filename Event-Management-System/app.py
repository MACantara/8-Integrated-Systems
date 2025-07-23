from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from datetime import datetime, timedelta
import json
import os

app = Flask(__name__)
app.secret_key = 'event-secret-key'

# Make datetime available in templates
@app.context_processor
def inject_datetime():
    return {
        'datetime': datetime,
        'timedelta': timedelta
    }

# Event data structures
events = [
    {
        'id': 1, 'name': 'Annual Corporate Conference', 'type': 'Conference',
        'date': '2025-02-15', 'start_time': '09:00', 'end_time': '17:00',
        'venue': 'Grand Ballroom', 'capacity': 200, 'attendees': 150,
        'organizer': 'Tech Corp Inc', 'contact_email': 'events@techcorp.com',
        'contact_phone': '555-1000', 'status': 'confirmed', 'budget': 25000.00,
        'description': 'Annual technology conference with keynote speakers',
        'requirements': 'AV equipment, catering, WiFi setup'
    },
    {
        'id': 2, 'name': 'Johnson-Smith Wedding', 'type': 'Wedding',
        'date': '2025-03-22', 'start_time': '14:00', 'end_time': '23:00',
        'venue': 'Garden Pavilion', 'capacity': 100, 'attendees': 85,
        'organizer': 'Emily Johnson', 'contact_email': 'emily.johnson@email.com',
        'contact_phone': '555-2000', 'status': 'confirmed', 'budget': 15000.00,
        'description': 'Outdoor wedding ceremony and reception',
        'requirements': 'Decorations, catering, music system, lighting'
    }
]

venues = [
    {'id': 1, 'name': 'Grand Ballroom', 'capacity': 300, 'type': 'Indoor', 'amenities': ['AV Equipment', 'Stage', 'WiFi', 'Air Conditioning']},
    {'id': 2, 'name': 'Garden Pavilion', 'capacity': 150, 'type': 'Outdoor', 'amenities': ['Natural Lighting', 'Garden View', 'Sound System']},
    {'id': 3, 'name': 'Conference Room A', 'capacity': 50, 'type': 'Indoor', 'amenities': ['Projector', 'Whiteboard', 'WiFi', 'Coffee Station']},
    {'id': 4, 'name': 'Rooftop Terrace', 'capacity': 80, 'type': 'Outdoor', 'amenities': ['City View', 'Bar Setup', 'Weather Protection']}
]

services = [
    {'id': 1, 'name': 'Catering Service', 'category': 'Food & Beverage', 'price_per_person': 45.00},
    {'id': 2, 'name': 'AV Equipment Rental', 'category': 'Technology', 'price_per_day': 500.00},
    {'id': 3, 'name': 'Decoration Setup', 'category': 'Decoration', 'price_per_event': 800.00},
    {'id': 4, 'name': 'Photography Service', 'category': 'Photography', 'price_per_event': 1200.00},
    {'id': 5, 'name': 'Security Service', 'category': 'Security', 'price_per_hour': 35.00}
]

bookings = []
event_staff = []
event_types = ['Conference', 'Wedding', 'Birthday Party', 'Corporate Meeting', 'Workshop', 'Exhibition', 'Seminar']

def check_venue_availability(venue_id, date, start_time, end_time, exclude_event_id=None):
    """Check if venue is available for the given date and time"""
    for event in events:
        if exclude_event_id and event['id'] == exclude_event_id:
            continue
        
        if (event['venue'] == next((v['name'] for v in venues if v['id'] == venue_id), '') and 
            event['date'] == date):
            
            event_start = datetime.strptime(event['start_time'], '%H:%M').time()
            event_end = datetime.strptime(event['end_time'], '%H:%M').time()
            new_start = datetime.strptime(start_time, '%H:%M').time()
            new_end = datetime.strptime(end_time, '%H:%M').time()
            
            # Check for time overlap
            if (new_start < event_end and new_end > event_start):
                return False
    return True

@app.route('/')
def index():
    total_events = len(events)
    upcoming_events = len([e for e in events if datetime.strptime(e['date'], '%Y-%m-%d').date() >= datetime.now().date()])
    total_venues = len(venues)
    total_revenue = sum([e.get('budget', 0) for e in events if e['status'] == 'confirmed'])
    
    return render_template('index.html',
                         total_events=total_events,
                         upcoming_events=upcoming_events,
                         total_venues=total_venues,
                         total_revenue=total_revenue)

@app.route('/events')
def events_page():
    return render_template('events.html', 
                         events=events, 
                         venues=venues,
                         event_types=event_types)

@app.route('/add_event', methods=['POST'])
def add_event():
    data = request.get_json() if request.is_json else request.form
    
    venue_id = int(data.get('venue_id'))
    venue_name = next((v['name'] for v in venues if v['id'] == venue_id), '')
    
    # Check venue availability
    if not check_venue_availability(venue_id, data.get('date'), data.get('start_time'), data.get('end_time')):
        if request.is_json:
            return jsonify({'success': False, 'message': 'Venue not available at this time'})
        flash('Venue not available at this time!', 'error')
        return redirect(url_for('events_page'))
    
    new_event = {
        'id': len(events) + 1,
        'name': data.get('name'),
        'type': data.get('type'),
        'date': data.get('date'),
        'start_time': data.get('start_time'),
        'end_time': data.get('end_time'),
        'venue': venue_name,
        'capacity': next((v['capacity'] for v in venues if v['id'] == venue_id), 0),
        'attendees': int(data.get('attendees', 0)),
        'organizer': data.get('organizer'),
        'contact_email': data.get('contact_email'),
        'contact_phone': data.get('contact_phone'),
        'status': 'pending',
        'budget': float(data.get('budget', 0)),
        'description': data.get('description', ''),
        'requirements': data.get('requirements', ''),
        'created_at': datetime.now().isoformat()
    }
    
    events.append(new_event)
    
    if request.is_json:
        return jsonify({'success': True, 'event': new_event})
    
    flash('Event created successfully!', 'success')
    return redirect(url_for('events_page'))

@app.route('/event/<int:event_id>')
def event_detail(event_id):
    event = next((e for e in events if e['id'] == event_id), None)
    if not event:
        flash('Event not found!', 'error')
        return redirect(url_for('events_page'))
    
    event_bookings = [b for b in bookings if b['event_id'] == event_id]
    assigned_staff = [s for s in event_staff if s['event_id'] == event_id]
    
    return render_template('event_detail.html', 
                         event=event, 
                         bookings=event_bookings,
                         staff=assigned_staff,
                         services=services)

@app.route('/venues')
def venues_page():
    return render_template('venues.html', venues=venues)

@app.route('/check_availability', methods=['POST'])
def check_availability():
    data = request.get_json()
    venue_id = int(data.get('venue_id'))
    date = data.get('date')
    start_time = data.get('start_time')
    end_time = data.get('end_time')
    
    available = check_venue_availability(venue_id, date, start_time, end_time)
    
    return jsonify({'available': available})

@app.route('/services')
def services_page():
    return render_template('services.html', services=services)

@app.route('/book_service', methods=['POST'])
def book_service():
    data = request.get_json() if request.is_json else request.form
    
    booking = {
        'id': len(bookings) + 1,
        'event_id': int(data.get('event_id')),
        'service_id': int(data.get('service_id')),
        'service_name': next((s['name'] for s in services if s['id'] == int(data.get('service_id'))), ''),
        'quantity': int(data.get('quantity', 1)),
        'unit_price': next((s.get('price_per_person', s.get('price_per_day', s.get('price_per_event', s.get('price_per_hour', 0)))) for s in services if s['id'] == int(data.get('service_id'))), 0),
        'total_price': 0,
        'status': 'booked',
        'notes': data.get('notes', ''),
        'created_at': datetime.now().isoformat()
    }
    
    booking['total_price'] = booking['quantity'] * booking['unit_price']
    bookings.append(booking)
    
    if request.is_json:
        return jsonify({'success': True, 'booking': booking})
    
    flash('Service booked successfully!', 'success')
    return redirect(request.referrer or url_for('events_page'))

@app.route('/assign_staff', methods=['POST'])
def assign_staff():
    data = request.get_json() if request.is_json else request.form
    
    staff_assignment = {
        'id': len(event_staff) + 1,
        'event_id': int(data.get('event_id')),
        'staff_name': data.get('staff_name'),
        'role': data.get('role'),
        'contact': data.get('contact'),
        'shift_start': data.get('shift_start'),
        'shift_end': data.get('shift_end'),
        'hourly_rate': float(data.get('hourly_rate', 0)),
        'status': 'assigned',
        'notes': data.get('notes', ''),
        'created_at': datetime.now().isoformat()
    }
    
    event_staff.append(staff_assignment)
    
    if request.is_json:
        return jsonify({'success': True, 'staff': staff_assignment})
    
    flash('Staff assigned successfully!', 'success')
    return redirect(request.referrer or url_for('events_page'))

@app.route('/update_event_status/<int:event_id>/<status>')
def update_event_status(event_id, status):
    event = next((e for e in events if e['id'] == event_id), None)
    if event:
        event['status'] = status
        flash(f'Event status updated to {status}!', 'success')
    else:
        flash('Event not found!', 'error')
    
    return redirect(url_for('events_page'))

@app.route('/calendar')
def calendar_page():
    # Get events for calendar view
    calendar_events = []
    for event in events:
        calendar_events.append({
            'title': event['name'],
            'date': event['date'],
            'venue': event['venue'],
            'time': f"{event['start_time']} - {event['end_time']}",
            'status': event['status']
        })
    
    return render_template('calendar.html', events=calendar_events)

@app.route('/reports')
def reports_page():
    # Generate various reports
    monthly_revenue = {}
    venue_utilization = {}
    
    for event in events:
        if event['status'] == 'confirmed':
            month = event['date'][:7]  # YYYY-MM
            if month not in monthly_revenue:
                monthly_revenue[month] = 0
            monthly_revenue[month] += event.get('budget', 0)
            
            venue = event['venue']
            if venue not in venue_utilization:
                venue_utilization[venue] = 0
            venue_utilization[venue] += 1
    
    return render_template('reports.html',
                         monthly_revenue=monthly_revenue,
                         venue_utilization=venue_utilization,
                         events=events,
                         venues=venues)

# API endpoints
@app.route('/api/events')
def api_events():
    return jsonify(events)

@app.route('/api/venues')
def api_venues():
    return jsonify(venues)

@app.route('/api/services')
def api_services():
    return jsonify(services)

@app.route('/api/bookings')
def api_bookings():
    return jsonify(bookings)

@app.route('/api/status')
def api_status():
    """System health check endpoint for central integration monitoring"""
    try:
        # Calculate event metrics
        upcoming_events = len([e for e in events if datetime.strptime(e['date'], '%Y-%m-%d').date() >= datetime.now().date()])
        confirmed_events = len([e for e in events if e['status'] == 'confirmed'])
        total_attendees = sum([e['attendees'] for e in events])
        total_budget = sum([e['budget'] for e in events])
        available_venues = len(venues)
        
        health_data = {
            'status': 'healthy',
            'timestamp': datetime.now().isoformat(),
            'system': 'Event Management',
            'port': 5005,
            'version': '1.0.0',
            'uptime': 'Available',
            'components': {
                'database': 'connected',
                'memory_usage': 'normal',
                'cpu_usage': 'normal',
                'venue_booking_system': 'operational'
            },
            'metrics': {
                'total_events': len(events),
                'upcoming_events': upcoming_events,
                'confirmed_events': confirmed_events,
                'total_attendees': total_attendees,
                'total_budget': round(total_budget, 2),
                'available_venues': available_venues,
                'total_services': len(services),
                'total_bookings': len(bookings)
            },
            'last_activity': datetime.now().isoformat()
        }
        
        return jsonify(health_data), 200
        
    except Exception as e:
        return jsonify({
            'status': 'unhealthy',
            'timestamp': datetime.now().isoformat(),
            'system': 'Event Management',
            'port': 5005,
            'error': str(e),
            'components': {
                'database': 'error',
                'memory_usage': 'unknown',
                'cpu_usage': 'unknown',
                'venue_booking_system': 'unknown'
            }
        }), 500

if __name__ == '__main__':
    app.run(debug=True, port=5005)
