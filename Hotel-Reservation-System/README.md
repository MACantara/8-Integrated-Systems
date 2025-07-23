# Grand Hotel Reservation System

A modern, responsive web-based hotel reservation system built with Flask, HTML, CSS, JavaScript, and Tailwind CSS.

## Features

- **Responsive Design**: Works perfectly on desktop, tablet, and mobile devices
- **Room Search**: Search for available rooms by date and number of guests
- **Real-time Availability**: Check room availability in real-time
- **Easy Booking**: Simple and intuitive booking process
- **Booking Management**: View and manage existing bookings
- **Contact System**: Contact form for customer inquiries
- **Modern UI**: Clean, professional design with smooth animations

## Technologies Used

- **Backend**: Python with Flask framework
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Tailwind CSS (via CDN)
- **Icons**: Bootstrap Icons
- **Template Engine**: Jinja2

## Room Types

1. **Standard Single** - $99/night (1 guest)
2. **Standard Double** - $129/night (2 guests)
3. **Deluxe Suite** - $199/night (4 guests)
4. **Executive Suite** - $299/night (4 guests)
5. **Presidential Suite** - $499/night (6 guests)

## Installation and Setup

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Step 1: Clone or Download the Project

If you have Git installed:
```bash
git clone <repository-url>
cd Hotel-Reservation-System
```

Or download and extract the project files to a folder.

### Step 2: Create a Virtual Environment (Recommended)

```bash
python -m venv hotel_env
```

### Step 3: Activate the Virtual Environment

**On Windows:**
```bash
hotel_env\Scripts\activate
```

**On macOS/Linux:**
```bash
source hotel_env/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
python app.py
```

The application will be available at `http://localhost:5000`

## Project Structure

```
Hotel-Reservation-System/
│
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
│
├── templates/            # HTML templates
│   ├── base.html         # Base template
│   ├── index.html        # Home page
│   ├── rooms.html        # Rooms page
│   ├── search_results.html # Search results
│   ├── booking.html      # Booking form
│   ├── confirmation.html # Booking confirmation
│   ├── my_bookings.html  # Booking search
│   ├── booking_details.html # Booking details
│   └── contact.html      # Contact page
│
└── static/              # Static files
    ├── style.css        # Custom CSS
    └── script.js        # Custom JavaScript
```

## Usage

### Making a Reservation

1. **Search for Rooms**: On the home page, select your check-in and check-out dates, and the number of guests
2. **View Available Rooms**: Browse through the available rooms that match your criteria
3. **Book a Room**: Click "Book Now" on your preferred room
4. **Enter Guest Details**: Fill in your personal information and any special requests
5. **Confirm Booking**: Review your booking details and confirm

### Managing Bookings

1. **View Bookings**: Go to "My Bookings" in the navigation
2. **Search**: Enter your booking ID and email address
3. **View Details**: See all your reservation details and important information

### Contact

Use the contact page to:
- Ask questions about reservations
- Request special accommodations
- Provide feedback
- Get general information

## Features in Detail

### Responsive Design
- Mobile-first approach
- Optimized for all screen sizes
- Touch-friendly interface

### Search Functionality
- Date validation
- Real-time availability checking
- Guest capacity filtering

### Booking System
- Form validation
- Booking confirmation
- Unique booking ID generation

### User Experience
- Smooth animations
- Loading states
- Flash messages for feedback
- Intuitive navigation

## Customization

### Adding New Room Types

Edit the `rooms` list in `app.py`:

```python
rooms = [
    {
        'id': 6,
        'type': 'New Room Type',
        'price': 399,
        'capacity': 3,
        'amenities': ['WiFi', 'TV', 'New Amenity']
    }
]
```

### Styling

- Modify `static/style.css` for custom styles
- Update `templates/base.html` for layout changes
- Tailwind classes can be used throughout the templates

### Functionality

- Add new routes in `app.py`
- Create corresponding templates
- Extend the JavaScript in `static/script.js`

## Production Considerations

For production deployment, consider:

1. **Database**: Replace in-memory storage with a proper database (PostgreSQL, MySQL)
2. **Security**: 
   - Change the secret key
   - Add CSRF protection
   - Implement user authentication
3. **Payment Integration**: Add payment processing
4. **Email Notifications**: Send confirmation emails
5. **Admin Panel**: Create an admin interface for managing bookings
6. **Caching**: Implement caching for better performance
7. **Environment Variables**: Use environment variables for configuration

## Browser Support

- Chrome 60+
- Firefox 60+
- Safari 12+
- Edge 79+

## License

This project is for educational purposes. Feel free to modify and use as needed.

## Support

For questions or issues, please contact the development team or use the contact form in the application.
