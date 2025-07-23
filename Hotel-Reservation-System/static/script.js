// Custom JavaScript for the hotel reservation system

// Utility functions
const utils = {
    // Format date for display
    formatDate: function(dateString) {
        const options = { year: 'numeric', month: 'long', day: 'numeric' };
        return new Date(dateString).toLocaleDateString(undefined, options);
    },

    // Validate date ranges
    validateDateRange: function(checkIn, checkOut) {
        const checkInDate = new Date(checkIn);
        const checkOutDate = new Date(checkOut);
        const today = new Date();
        
        if (checkInDate < today) {
            return { valid: false, message: 'Check-in date cannot be in the past' };
        }
        
        if (checkOutDate <= checkInDate) {
            return { valid: false, message: 'Check-out date must be after check-in date' };
        }
        
        return { valid: true };
    },

    // Show loading state
    showLoading: function(button) {
        const originalText = button.innerHTML;
        button.innerHTML = '<span class="loading"></span> Loading...';
        button.disabled = true;
        return originalText;
    },

    // Hide loading state
    hideLoading: function(button, originalText) {
        button.innerHTML = originalText;
        button.disabled = false;
    }
};

// Form validation
const formValidation = {
    // Validate search form
    validateSearchForm: function(form) {
        const checkIn = form.check_in.value;
        const checkOut = form.check_out.value;
        
        const validation = utils.validateDateRange(checkIn, checkOut);
        
        if (!validation.valid) {
            alert(validation.message);
            return false;
        }
        
        return true;
    },

    // Validate booking form
    validateBookingForm: function(form) {
        const requiredFields = ['guest_name', 'guest_email', 'guest_phone'];
        
        for (let field of requiredFields) {
            if (!form[field].value.trim()) {
                alert(`Please fill in the ${field.replace('guest_', '').replace('_', ' ')} field`);
                form[field].focus();
                return false;
            }
        }
        
        // Validate email format
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!emailRegex.test(form.guest_email.value)) {
            alert('Please enter a valid email address');
            form.guest_email.focus();
            return false;
        }
        
        return true;
    }
};

// Room search functionality
const roomSearch = {
    init: function() {
        const searchForm = document.querySelector('form[action*="search"]');
        if (searchForm) {
            searchForm.addEventListener('submit', this.handleSearch.bind(this));
        }
    },

    handleSearch: function(event) {
        const form = event.target;
        
        if (!formValidation.validateSearchForm(form)) {
            event.preventDefault();
            return false;
        }
        
        const submitButton = form.querySelector('button[type="submit"]');
        if (submitButton) {
            utils.showLoading(submitButton);
        }
    }
};

// Booking functionality
const booking = {
    init: function() {
        const bookingForm = document.querySelector('form[action*="confirm_booking"]');
        if (bookingForm) {
            bookingForm.addEventListener('submit', this.handleBooking.bind(this));
        }
    },

    handleBooking: function(event) {
        const form = event.target;
        
        if (!formValidation.validateBookingForm(form)) {
            event.preventDefault();
            return false;
        }
        
        const submitButton = form.querySelector('button[type="submit"]');
        if (submitButton) {
            utils.showLoading(submitButton);
        }
    }
};

// Date picker functionality
const datePicker = {
    init: function() {
        this.setupDateInputs();
        this.setupDateValidation();
    },

    setupDateInputs: function() {
        const today = new Date().toISOString().split('T')[0];
        const tomorrow = new Date();
        tomorrow.setDate(tomorrow.getDate() + 1);
        const tomorrowStr = tomorrow.toISOString().split('T')[0];
        
        const checkInInputs = document.querySelectorAll('input[name="check_in"]');
        const checkOutInputs = document.querySelectorAll('input[name="check_out"]');
        
        checkInInputs.forEach(input => {
            input.min = today;
        });
        
        checkOutInputs.forEach(input => {
            input.min = tomorrowStr;
        });
    },

    setupDateValidation: function() {
        const checkInInputs = document.querySelectorAll('input[name="check_in"]');
        
        checkInInputs.forEach(checkInInput => {
            checkInInput.addEventListener('change', function() {
                const checkInDate = new Date(this.value);
                checkInDate.setDate(checkInDate.getDate() + 1);
                
                const checkOutInputs = document.querySelectorAll('input[name="check_out"]');
                checkOutInputs.forEach(checkOutInput => {
                    checkOutInput.min = checkInDate.toISOString().split('T')[0];
                    
                    // Clear check-out if it's now invalid
                    if (checkOutInput.value && checkOutInput.value <= this.value) {
                        checkOutInput.value = '';
                    }
                });
            });
        });
    }
};

// Navigation functionality
const navigation = {
    init: function() {
        this.setupMobileMenu();
        this.setupSmoothScrolling();
    },

    setupMobileMenu: function() {
        // Add mobile menu toggle if needed
        const nav = document.querySelector('nav');
        if (nav && window.innerWidth <= 768) {
            // Mobile menu functionality can be added here
        }
    },

    setupSmoothScrolling: function() {
        const links = document.querySelectorAll('a[href^="#"]');
        links.forEach(link => {
            link.addEventListener('click', function(e) {
                e.preventDefault();
                const target = document.querySelector(this.getAttribute('href'));
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth'
                    });
                }
            });
        });
    }
};

// Flash message functionality
const flashMessages = {
    init: function() {
        this.setupAutoHide();
        this.setupCloseButtons();
    },

    setupAutoHide: function() {
        const alerts = document.querySelectorAll('.alert');
        alerts.forEach(alert => {
            setTimeout(() => {
                this.fadeOut(alert);
            }, 5000);
        });
    },

    setupCloseButtons: function() {
        const closeButtons = document.querySelectorAll('.alert button');
        closeButtons.forEach(button => {
            button.addEventListener('click', function() {
                flashMessages.fadeOut(this.parentElement);
            });
        });
    },

    fadeOut: function(element) {
        element.style.transition = 'opacity 0.5s';
        element.style.opacity = '0';
        setTimeout(() => {
            if (element.parentNode) {
                element.parentNode.removeChild(element);
            }
        }, 500);
    }
};

// Initialize everything when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    roomSearch.init();
    booking.init();
    datePicker.init();
    navigation.init();
    flashMessages.init();
    
    // Add smooth animations to elements
    const animatedElements = document.querySelectorAll('.room-card, .btn-hover');
    animatedElements.forEach(element => {
        element.style.transition = 'all 0.3s ease';
    });
});

// Expose utilities globally
window.hotelUtils = utils;
