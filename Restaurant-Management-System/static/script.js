// Restaurant Management System JavaScript

class RestaurantManager {
    constructor() {
        this.initializeEventListeners();
        this.loadData();
    }

    initializeEventListeners() {
        // Reservation form handling
        const reservationForm = document.getElementById('reservationForm');
        if (reservationForm) {
            reservationForm.addEventListener('submit', this.handleReservation.bind(this));
        }

        // Order form handling
        const orderForm = document.getElementById('orderForm');
        if (orderForm) {
            orderForm.addEventListener('submit', this.handleOrder.bind(this));
        }

        // Menu item selection
        document.addEventListener('click', (e) => {
            if (e.target.classList.contains('add-to-order')) {
                this.addToOrder(e.target.dataset.itemId);
            }
        });

        // Order status updates
        document.addEventListener('click', (e) => {
            if (e.target.classList.contains('update-status')) {
                this.updateOrderStatus(e.target.dataset.orderId, e.target.dataset.status);
            }
        });
    }

    async loadData() {
        try {
            // Load menu, reservations, and orders data
            this.menu = await this.fetchData('/api/menu');
            this.reservations = await this.fetchData('/api/reservations');
            this.orders = await this.fetchData('/api/orders');
            
            this.updateDashboard();
        } catch (error) {
            console.error('Error loading data:', error);
        }
    }

    async fetchData(url) {
        const response = await fetch(url);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return await response.json();
    }

    handleReservation(e) {
        e.preventDefault();
        const formData = new FormData(e.target);
        const reservationData = Object.fromEntries(formData);

        // Validate form data
        if (!this.validateReservation(reservationData)) {
            return;
        }

        // Submit reservation
        this.submitReservation(reservationData);
    }

    validateReservation(data) {
        if (!data.customer_name || !data.email || !data.phone || !data.date || !data.time) {
            this.showNotification('Please fill in all required fields', 'error');
            return false;
        }

        if (!this.isValidEmail(data.email)) {
            this.showNotification('Please enter a valid email address', 'error');
            return false;
        }

        return true;
    }

    async submitReservation(data) {
        try {
            const response = await fetch('/make_reservation', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(data)
            });

            if (response.ok) {
                this.showNotification('Reservation confirmed successfully!', 'success');
                document.getElementById('reservationForm').reset();
                this.loadData();
            } else {
                throw new Error('Failed to make reservation');
            }
        } catch (error) {
            this.showNotification('Error making reservation. Please try again.', 'error');
        }
    }

    handleOrder(e) {
        e.preventDefault();
        const formData = new FormData(e.target);
        const orderData = Object.fromEntries(formData);

        if (this.currentOrder && this.currentOrder.length > 0) {
            orderData.items = JSON.stringify(this.currentOrder);
            orderData.total_amount = this.calculateTotal();
            this.submitOrder(orderData);
        } else {
            this.showNotification('Please add items to your order', 'error');
        }
    }

    async submitOrder(data) {
        try {
            const response = await fetch('/place_order', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(data)
            });

            if (response.ok) {
                this.showNotification('Order placed successfully!', 'success');
                document.getElementById('orderForm').reset();
                this.currentOrder = [];
                this.updateOrderDisplay();
                this.loadData();
            } else {
                throw new Error('Failed to place order');
            }
        } catch (error) {
            this.showNotification('Error placing order. Please try again.', 'error');
        }
    }

    addToOrder(itemId) {
        if (!this.currentOrder) {
            this.currentOrder = [];
        }

        const menuItem = this.menu.find(item => item.id == itemId);
        if (menuItem) {
            const existingItem = this.currentOrder.find(item => item.id == itemId);
            if (existingItem) {
                existingItem.quantity += 1;
            } else {
                this.currentOrder.push({
                    id: menuItem.id,
                    name: menuItem.name,
                    price: menuItem.price,
                    quantity: 1
                });
            }
            this.updateOrderDisplay();
        }
    }

    updateOrderDisplay() {
        const orderDisplay = document.getElementById('currentOrder');
        if (!orderDisplay || !this.currentOrder) return;

        if (this.currentOrder.length === 0) {
            orderDisplay.innerHTML = '<p class="text-gray-500">No items in order</p>';
            return;
        }

        const orderHTML = this.currentOrder.map(item => `
            <div class="flex justify-between items-center py-2 border-b">
                <div>
                    <span class="font-medium">${item.name}</span>
                    <span class="text-gray-500 ml-2">x${item.quantity}</span>
                </div>
                <span class="font-semibold">$${(item.price * item.quantity).toFixed(2)}</span>
            </div>
        `).join('');

        const total = this.calculateTotal();
        orderDisplay.innerHTML = `
            ${orderHTML}
            <div class="flex justify-between items-center py-2 mt-2 border-t font-bold">
                <span>Total:</span>
                <span>$${total.toFixed(2)}</span>
            </div>
        `;
    }

    calculateTotal() {
        if (!this.currentOrder) return 0;
        return this.currentOrder.reduce((total, item) => total + (item.price * item.quantity), 0);
    }

    async updateOrderStatus(orderId, status) {
        try {
            const response = await fetch(`/update_order_status/${orderId}/${status}`);
            if (response.ok) {
                this.showNotification(`Order status updated to ${status}`, 'success');
                this.loadData();
            }
        } catch (error) {
            this.showNotification('Error updating order status', 'error');
        }
    }

    updateDashboard() {
        // Update statistics if on dashboard page
        if (document.getElementById('dashboardStats')) {
            this.updateStatistics();
        }
    }

    updateStatistics() {
        const todayReservations = this.reservations.filter(r => 
            new Date(r.date).toDateString() === new Date().toDateString()
        );
        
        const todayOrders = this.orders.filter(o => 
            new Date(o.order_time).toDateString() === new Date().toDateString()
        );

        const todayRevenue = todayOrders.reduce((total, order) => total + order.total_amount, 0);

        // Update DOM elements if they exist
        this.updateStat('todayReservations', todayReservations.length);
        this.updateStat('todayOrders', todayOrders.length);
        this.updateStat('todayRevenue', `$${todayRevenue.toFixed(2)}`);
    }

    updateStat(elementId, value) {
        const element = document.getElementById(elementId);
        if (element) {
            element.textContent = value;
        }
    }

    showNotification(message, type = 'info') {
        const notification = document.createElement('div');
        notification.className = `notification fixed top-4 right-4 z-50 p-4 rounded-md shadow-lg ${
            type === 'success' ? 'bg-green-100 text-green-800 border border-green-200' :
            type === 'error' ? 'bg-red-100 text-red-800 border border-red-200' :
            'bg-blue-100 text-blue-800 border border-blue-200'
        }`;
        
        notification.innerHTML = `
            <div class="flex items-center">
                <i class="bi ${
                    type === 'success' ? 'bi-check-circle' :
                    type === 'error' ? 'bi-exclamation-triangle' :
                    'bi-info-circle'
                } mr-2"></i>
                <span>${message}</span>
                <button class="ml-2 text-lg" onclick="this.parentElement.parentElement.remove()">×</button>
            </div>
        `;

        document.body.appendChild(notification);

        // Auto remove after 5 seconds
        setTimeout(() => {
            if (notification.parentElement) {
                notification.remove();
            }
        }, 5000);
    }

    isValidEmail(email) {
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        return emailRegex.test(email);
    }
}

// Initialize the restaurant manager when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    window.restaurantManager = new RestaurantManager();
});

// Utility functions
function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString();
}

function formatTime(timeString) {
    const time = new Date(`2000-01-01T${timeString}`);
    return time.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
}

function formatCurrency(amount) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD'
    }).format(amount);
}
