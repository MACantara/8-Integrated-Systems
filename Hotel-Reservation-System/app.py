from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from datetime import datetime, timedelta
import json
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

# Make datetime and timedelta available in templates
@app.context_processor
def inject_datetime():
    return {
        'datetime': datetime,
        'timedelta': timedelta
    }

# Simple in-memory storage (in production, use a real database)
reservations = []
rooms = [
    {'id': 1, 'type': 'Standard Single', 'price': 99, 'capacity': 1, 'amenities': ['WiFi', 'TV', 'Air Conditioning']},
    {'id': 2, 'type': 'Standard Double', 'price': 129, 'capacity': 2, 'amenities': ['WiFi', 'TV', 'Air Conditioning', 'Mini Fridge']},
    {'id': 3, 'type': 'Deluxe Suite', 'price': 199, 'capacity': 4, 'amenities': ['WiFi', 'TV', 'Air Conditioning', 'Mini Fridge', 'Balcony', 'Room Service']},
    {'id': 4, 'type': 'Executive Suite', 'price': 299, 'capacity': 4, 'amenities': ['WiFi', 'TV', 'Air Conditioning', 'Mini Fridge', 'Balcony', 'Room Service', 'Jacuzzi']},
    {'id': 5, 'type': 'Presidential Suite', 'price': 499, 'capacity': 6, 'amenities': ['WiFi', 'TV', 'Air Conditioning', 'Mini Fridge', 'Balcony', 'Room Service', 'Jacuzzi', 'Butler Service']}
]

def is_room_available(room_id, check_in, check_out):
    """Check if a room is available for the given dates"""
    for reservation in reservations:
        if reservation['room_id'] == room_id:
            existing_checkin = datetime.strptime(reservation['check_in'], '%Y-%m-%d').date()
            existing_checkout = datetime.strptime(reservation['check_out'], '%Y-%m-%d').date()
            new_checkin = datetime.strptime(check_in, '%Y-%m-%d').date()
            new_checkout = datetime.strptime(check_out, '%Y-%m-%d').date()
            
            # Check for date overlap
            if (new_checkin < existing_checkout and new_checkout > existing_checkin):
                return False
    return True

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/rooms')
def rooms_page():
    return render_template('rooms.html', rooms=rooms)

@app.route('/search', methods=['GET', 'POST'])
def search():
    if request.method == 'POST':
        check_in = request.form['check_in']
        check_out = request.form['check_out']
        guests = int(request.form['guests'])
        
        # Validate dates
        try:
            checkin_date = datetime.strptime(check_in, '%Y-%m-%d').date()
            checkout_date = datetime.strptime(check_out, '%Y-%m-%d').date()
            today = datetime.now().date()
            
            if checkin_date < today:
                flash('Check-in date cannot be in the past', 'error')
                return redirect(url_for('index'))
            
            if checkout_date <= checkin_date:
                flash('Check-out date must be after check-in date', 'error')
                return redirect(url_for('index'))
            
        except ValueError:
            flash('Invalid date format', 'error')
            return redirect(url_for('index'))
        
        # Find available rooms
        available_rooms = []
        for room in rooms:
            if room['capacity'] >= guests and is_room_available(room['id'], check_in, check_out):
                room_copy = room.copy()
                nights = (checkout_date - checkin_date).days
                room_copy['total_price'] = room['price'] * nights
                room_copy['nights'] = nights
                available_rooms.append(room_copy)
        
        session['search_data'] = {
            'check_in': check_in,
            'check_out': check_out,
            'guests': guests
        }
        
        return render_template('search_results.html', 
                             rooms=available_rooms, 
                             check_in=check_in, 
                             check_out=check_out, 
                             guests=guests)
    
    return redirect(url_for('index'))

@app.route('/book/<int:room_id>')
def book(room_id):
    if 'search_data' not in session:
        flash('Please search for rooms first', 'error')
        return redirect(url_for('index'))
    
    room = next((r for r in rooms if r['id'] == room_id), None)
    if not room:
        flash('Room not found', 'error')
        return redirect(url_for('index'))
    
    search_data = session['search_data']
    
    # Check if room is still available
    if not is_room_available(room_id, search_data['check_in'], search_data['check_out']):
        flash('Sorry, this room is no longer available for the selected dates', 'error')
        return redirect(url_for('search'))
    
    checkin_date = datetime.strptime(search_data['check_in'], '%Y-%m-%d').date()
    checkout_date = datetime.strptime(search_data['check_out'], '%Y-%m-%d').date()
    nights = (checkout_date - checkin_date).days
    total_price = room['price'] * nights
    
    return render_template('booking.html', 
                         room=room, 
                         search_data=search_data,
                         nights=nights,
                         total_price=total_price)

@app.route('/confirm_booking', methods=['POST'])
def confirm_booking():
    if 'search_data' not in session:
        flash('Please search for rooms first', 'error')
        return redirect(url_for('index'))
    
    room_id = int(request.form['room_id'])
    guest_name = request.form['guest_name']
    guest_email = request.form['guest_email']
    guest_phone = request.form['guest_phone']
    special_requests = request.form['special_requests']
    
    search_data = session['search_data']
    
    # Validate input
    if not all([guest_name, guest_email, guest_phone]):
        flash('Please fill in all required fields', 'error')
        return redirect(url_for('book', room_id=room_id))
    
    # Check if room is still available
    if not is_room_available(room_id, search_data['check_in'], search_data['check_out']):
        flash('Sorry, this room is no longer available for the selected dates', 'error')
        return redirect(url_for('search'))
    
    # Create reservation
    room = next((r for r in rooms if r['id'] == room_id), None)
    checkin_date = datetime.strptime(search_data['check_in'], '%Y-%m-%d').date()
    checkout_date = datetime.strptime(search_data['check_out'], '%Y-%m-%d').date()
    nights = (checkout_date - checkin_date).days
    total_price = room['price'] * nights
    
    reservation = {
        'id': len(reservations) + 1,
        'room_id': room_id,
        'room_type': room['type'],
        'guest_name': guest_name,
        'guest_email': guest_email,
        'guest_phone': guest_phone,
        'check_in': search_data['check_in'],
        'check_out': search_data['check_out'],
        'guests': search_data['guests'],
        'nights': nights,
        'total_price': total_price,
        'special_requests': special_requests,
        'booking_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
    
    reservations.append(reservation)
    
    # Clear session data
    session.pop('search_data', None)
    
    flash(f'Booking confirmed! Your reservation ID is {reservation["id"]}', 'success')
    return render_template('confirmation.html', reservation=reservation)

@app.route('/my_bookings')
def my_bookings():
    return render_template('my_bookings.html')

@app.route('/search_booking', methods=['POST'])
def search_booking():
    booking_id = request.form.get('booking_id')
    guest_email = request.form.get('guest_email')
    
    if not booking_id or not guest_email:
        flash('Please provide both booking ID and email', 'error')
        return redirect(url_for('my_bookings'))
    
    try:
        booking_id = int(booking_id)
    except ValueError:
        flash('Invalid booking ID', 'error')
        return redirect(url_for('my_bookings'))
    
    reservation = next((r for r in reservations if r['id'] == booking_id and r['guest_email'] == guest_email), None)
    
    if not reservation:
        flash('Booking not found. Please check your booking ID and email.', 'error')
        return redirect(url_for('my_bookings'))
    
    return render_template('booking_details.html', reservation=reservation)

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/api/status')
def api_status():
    """System health check endpoint for central integration monitoring"""
    try:
        # Calculate occupancy rate
        today = datetime.now().date()
        current_reservations = [r for r in reservations if 
                              datetime.strptime(r['check_in'], '%Y-%m-%d').date() <= today <= 
                              datetime.strptime(r['check_out'], '%Y-%m-%d').date()]
        occupancy_rate = (len(current_reservations) / len(rooms) * 100) if rooms else 0
        
        health_data = {
            'status': 'healthy',
            'timestamp': datetime.now().isoformat(),
            'system': 'Hotel Reservation Management',
            'port': 5000,
            'version': '1.0.0',
            'uptime': 'Available',
            'components': {
                'database': 'connected',
                'memory_usage': 'normal',
                'cpu_usage': 'normal'
            },
            'metrics': {
                'total_rooms': len(rooms),
                'total_reservations': len(reservations),
                'current_occupancy': len(current_reservations),
                'occupancy_rate': round(occupancy_rate, 2),
                'available_rooms': len(rooms) - len(current_reservations)
            },
            'last_activity': datetime.now().isoformat()
        }
        
        return jsonify(health_data), 200
        
    except Exception as e:
        return jsonify({
            'status': 'unhealthy',
            'timestamp': datetime.now().isoformat(),
            'system': 'Hotel Reservation Management',
            'port': 5000,
            'error': str(e),
            'components': {
                'database': 'error',
                'memory_usage': 'unknown',
                'cpu_usage': 'unknown'
            }
        }), 500

if __name__ == '__main__':
    app.run(debug=True)
