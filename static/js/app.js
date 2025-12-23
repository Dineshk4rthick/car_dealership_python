// Car Showroom Management System - JavaScript

// Navigation
document.querySelectorAll('.nav-item').forEach(item => {
    item.addEventListener('click', function(e) {
        e.preventDefault();
        
        // Update active nav item
        document.querySelectorAll('.nav-item').forEach(nav => nav.classList.remove('active'));
        this.classList.add('active');
        
        // Show corresponding page
        const page = this.dataset.page;
        document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
        document.getElementById(`${page}-page`).classList.add('active');
        
        // Load data for the page
        loadPageData(page);
    });
});

// Load page data
function loadPageData(page) {
    switch(page) {
        case 'dashboard':
            loadDashboard();
            break;
        case 'cars':
            loadCars();
            break;
        case 'customers':
            loadCustomers();
            break;
        case 'sales':
            loadBookingQueue();
            loadSales();
            break;
        case 'loans':
            loadLoans();
            loadLoanSummary();
            break;
        case 'reports':
            loadReports();
            break;
    }
}

// Dashboard
async function loadDashboard() {
    try {
        const response = await fetch('/api/reports/dashboard');
        const data = await response.json();
        
        document.getElementById('total-cars').textContent = data.total_cars;
        document.getElementById('total-customers').textContent = data.total_customers;
        document.getElementById('total-sales').textContent = data.total_sales;
        document.getElementById('total-revenue').textContent = `$${data.total_revenue.toLocaleString()}`;
        
        loadRecentSales();
    } catch (error) {
        console.error('Error loading dashboard:', error);
    }
}

async function loadRecentSales() {
    try {
        const response = await fetch('/api/recent-sales');
        const sales = await response.json();
        
        const container = document.getElementById('recent-sales-list');
        container.innerHTML = '';
        
        if (sales.length === 0) {
            container.innerHTML = '<p style="color: #95a5a6;">No recent sales</p>';
        } else {
            sales.forEach(sale => {
                const item = document.createElement('div');
                item.className = 'list-item';
                
                // Format date to be more readable
                const saleDate = new Date(sale.date);
                const formattedDate = saleDate.toLocaleDateString('en-US', { 
                    month: 'short', 
                    day: 'numeric', 
                    year: 'numeric' 
                });
                
                item.innerHTML = `
                    <div style="display: flex; justify-content: space-between; align-items: start; margin-bottom: 5px;">
                        <div>
                            <strong style="color: #2c3e50; font-size: 14px;">${sale.car}</strong><br>
                            <span style="color: #7f8c8d; font-size: 13px;">
                                <i class="fas fa-user"></i> ${sale.customer}
                            </span>
                        </div>
                        <div style="text-align: right;">
                            <span style="color: #43e97b; font-weight: bold; font-size: 15px;">$${sale.price.toLocaleString()}</span><br>
                            <span style="color: #95a5a6; font-size: 12px;">${formattedDate}</span>
                        </div>
                    </div>
                    <div style="margin-top: 5px; padding-top: 5px; border-top: 1px solid #ecf0f1;">
                        <span style="color: #667eea; font-size: 12px;">
                            <i class="fas fa-credit-card"></i> ${sale.payment}
                        </span>
                    </div>
                `;
                container.appendChild(item);
            });
        }
    } catch (error) {
        console.error('Error loading recent sales:', error);
    }
}

// Cars Management
let currentCarId = null;

// Create car card element
function createCarCard(car) {
    const card = document.createElement('div');
    card.className = 'car-card';
    card.dataset.carId = car.id;
    
    // Use custom image URL if available, otherwise show car icon
    const imageHTML = car.image_url
        ? `<img src="${car.image_url}" alt="${car.brand} ${car.model}" onerror="this.style.display='none'; this.nextElementSibling.style.display='flex';">
           <i class="fas fa-car" style="display:none;"></i>`
        : `<i class="fas fa-car"></i>`;
    
    card.innerHTML = `
        <div class="car-card-image">
            ${imageHTML}
            <span class="car-status-badge ${car.status.toLowerCase()}">${car.status}</span>
        </div>
        <div class="car-card-content">
            <div class="car-card-header">
                <div class="car-title">
                    <div class="car-brand">${car.brand}</div>
                    <h3 class="car-model">${car.model}</h3>
                </div>
                <div class="car-price">$${car.price.toLocaleString()}</div>
            </div>
            
            <div class="car-info-row">
                <span class="car-info-label"><i class="fas fa-calendar"></i> Year</span>
                <span class="car-info-value">${car.year}</span>
            </div>
            
            <div class="car-info-row">
                <span class="car-info-label"><i class="fas fa-warehouse"></i> Stock</span>
                <span class="car-info-value">${car.quantity} Units</span>
            </div>
            
            <div class="car-details-expanded">
                <div class="car-details-grid">
                    <div class="car-detail-item">
                        <div class="car-detail-label">Car ID</div>
                        <div class="car-detail-value">#${car.id}</div>
                    </div>
                    <div class="car-detail-item">
                        <div class="car-detail-label">Color</div>
                        <div class="car-detail-value">${car.color}</div>
                    </div>
                    <div class="car-detail-item">
                        <div class="car-detail-label">Status</div>
                        <div class="car-detail-value">${car.status}</div>
                    </div>
                    <div class="car-detail-item">
                        <div class="car-detail-label">Price</div>
                        <div class="car-detail-value">$${car.price.toLocaleString()}</div>
                    </div>
                </div>
                <div class="car-actions">
                    <button class="car-action-btn delete" onclick="deleteCar(${car.id}); event.stopPropagation();">
                        <i class="fas fa-trash"></i> Delete
                    </button>
                </div>
            </div>
            
            <div class="expand-indicator">
                <i class="fas fa-chevron-down"></i> Click to expand
            </div>
        </div>
    `;
    
    // Add click handler for expand/collapse
    card.addEventListener('click', function(e) {
        // Don't toggle if clicking on action buttons
        if (e.target.closest('.car-action-btn')) return;
        
        this.classList.toggle('expanded');
        const indicator = this.querySelector('.expand-indicator');
        if (this.classList.contains('expanded')) {
            indicator.innerHTML = '<i class="fas fa-chevron-up"></i> Click to collapse';
        } else {
            indicator.innerHTML = '<i class="fas fa-chevron-down"></i> Click to expand';
        }
    });
    
    return card;
}

async function loadCars() {
    try {
        const response = await fetch('/api/cars');
        const cars = await response.json();
        
        const container = document.getElementById('cars-grid-container');
        container.innerHTML = '';
        
        if (cars.length === 0) {
            container.innerHTML = '<p style="text-align:center; color: #95a5a6; padding: 40px;">No cars available</p>';
            return;
        }
        
        cars.forEach(car => {
            container.appendChild(createCarCard(car));
        });
    } catch (error) {
        console.error('Error loading cars:', error);
    }
}

async function searchCars() {
    const keyword = document.getElementById('car-search').value;
    if (!keyword) {
        loadCars();
        return;
    }
    
    try {
        const response = await fetch(`/api/cars/search?keyword=${keyword}`);
        const cars = await response.json();
        
        const container = document.getElementById('cars-grid-container');
        container.innerHTML = '';
        
        if (cars.length === 0) {
            container.innerHTML = '<p style="text-align:center; color: #95a5a6; padding: 40px;">No cars found matching your search</p>';
            return;
        }
        
        cars.forEach(car => {
            container.appendChild(createCarCard(car));
        });
    } catch (error) {
        console.error('Error loading cars:', error);
    }
}

async function searchByPriceRange() {
    const min = prompt('Enter minimum price:');
    const max = prompt('Enter maximum price:');
    
    if (!min || !max) return;
    
    try {
        const response = await fetch(`/api/cars/search-price-range?min=${min}&max=${max}`);
        const cars = await response.json();
        
        const container = document.getElementById('cars-grid-container');
        container.innerHTML = '';
        
        if (cars.length === 0) {
            container.innerHTML = '<p style="text-align:center; color: #95a5a6; padding: 40px;">No cars found in this price range</p>';
            return;
        }
        
        cars.forEach(car => {
            container.appendChild(createCarCard(car));
        });
    } catch (error) {
        console.error('Error searching by price range:', error);
    }
}

function showAddCarModal() {
    document.getElementById('add-car-modal').style.display = 'block';
    // Clear image preview when opening modal
    document.getElementById('image-preview').innerHTML = '';
}

function previewImage(event) {
    const preview = document.getElementById('image-preview');
    const file = event.target.files[0];
    
    if (file) {
        const reader = new FileReader();
        reader.onload = function(e) {
            preview.innerHTML = `
                <div style="text-align: center;">
                    <img src="${e.target.result}" alt="Preview" style="max-width: 200px; max-height: 200px; border-radius: 10px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);">
                    <p style="color: #43e97b; font-size: 12px; margin-top: 8px;">✓ Image ready to upload</p>
                </div>
            `;
        };
        reader.readAsDataURL(file);
    } else {
        preview.innerHTML = '';
    }
}

async function addCar(event) {
    event.preventDefault();
    
    // Use FormData to handle file upload
    const formData = new FormData();
    formData.append('brand', document.getElementById('car-brand').value);
    formData.append('model', document.getElementById('car-model').value);
    formData.append('year', document.getElementById('car-year').value);
    formData.append('price', document.getElementById('car-price').value);
    formData.append('color', document.getElementById('car-color').value);
    formData.append('quantity', document.getElementById('car-quantity').value);
    
    // Add image file if selected
    const imageFile = document.getElementById('car-image').files[0];
    if (imageFile) {
        formData.append('image', imageFile);
    }
    
    try {
        const response = await fetch('/api/cars', {
            method: 'POST',
            body: formData  // Don't set Content-Type header, browser will set it automatically with boundary
        });
        
        const result = await response.json();
        alert(result.message);
        
        if (result.success) {
            closeModal('add-car-modal');
            loadCars();
            event.target.reset();
            document.getElementById('image-preview').innerHTML = '';
        }
    } catch (error) {
        console.error('Error adding car:', error);
        alert('Failed to add car');
    }
}

async function deleteCar(id) {
    if (!confirm('Are you sure you want to delete this car?')) return;
    
    try {
        const response = await fetch(`/api/cars/${id}`, {method: 'DELETE'});
        const result = await response.json();
        alert(result.message);
        
        if (result.success) {
            loadCars();
        }
    } catch (error) {
        console.error('Error deleting car:', error);
    }
}

// Customers Management
async function loadCustomers() {
    try {
        const response = await fetch('/api/customers');
        const customers = await response.json();
        
        const tbody = document.getElementById('customers-tbody');
        tbody.innerHTML = '';
        
        customers.forEach(customer => {
            const row = document.createElement('tr');
            row.innerHTML = `
                <td>${customer.id}</td>
                <td>${customer.name}</td>
                <td>${customer.phone}</td>
                <td>${customer.email || '-'}</td>
                <td>${customer.address || '-'}</td>
            `;
            tbody.appendChild(row);
        });
    } catch (error) {
        console.error('Error loading customers:', error);
    }
}

function showAddCustomerModal() {
    document.getElementById('add-customer-modal').style.display = 'block';
}

async function addCustomer(event) {
    event.preventDefault();
    
    const data = {
        name: document.getElementById('customer-name').value,
        phone: document.getElementById('customer-phone').value,
        email: document.getElementById('customer-email').value,
        address: document.getElementById('customer-address').value
    };
    
    try {
        const response = await fetch('/api/customers', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(data)
        });
        
        const result = await response.json();
        alert(result.message);
        
        if (result.success) {
            closeModal('add-customer-modal');
            loadCustomers();
            event.target.reset();
        }
    } catch (error) {
        console.error('Error adding customer:', error);
        alert('Failed to add customer');
    }
}

// Sales & Booking
async function loadBookingQueue() {
    try {
        const response = await fetch('/api/booking-queue');
        const bookings = await response.json();
        
        const container = document.getElementById('booking-queue-list');
        container.innerHTML = '';
        
        if (bookings.length === 0) {
            container.innerHTML = '<p style="color: #95a5a6;">Queue is empty</p>';
        } else {
            bookings.forEach((booking, index) => {
                const item = document.createElement('div');
                item.className = 'list-item';
                item.innerHTML = `
                    <strong>Position ${index + 1}:</strong> ${booking.customer_name}<br>
                    Phone: ${booking.customer_phone}<br>
                    Preference: ${booking.car_preference}
                `;
                container.appendChild(item);
            });
        }
    } catch (error) {
        console.error('Error loading booking queue:', error);
    }
}

function showAddBookingModal() {
    document.getElementById('add-booking-modal').style.display = 'block';
}

async function addToQueue(event) {
    event.preventDefault();
    
    const data = {
        customer_name: document.getElementById('booking-name').value,
        customer_phone: document.getElementById('booking-phone').value,
        car_preference: document.getElementById('booking-preference').value
    };
    
    try {
        const response = await fetch('/api/booking-queue', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(data)
        });
        
        const result = await response.json();
        alert(result.message);
        
        if (result.success) {
            closeModal('add-booking-modal');
            loadBookingQueue();
            event.target.reset();
        }
    } catch (error) {
        console.error('Error adding to queue:', error);
    }
}

async function processNextBooking() {
    try {
        const response = await fetch('/api/booking-queue/process', {method: 'POST'});
        const result = await response.json();
        
        if (result.success) {
            alert(`Processing booking for: ${result.booking.customer_name}`);
            loadBookingQueue();
        } else {
            alert(result.message);
        }
    } catch (error) {
        console.error('Error processing booking:', error);
    }
}

async function loadSales() {
    try {
        const response = await fetch('/api/sales');
        const sales = await response.json();
        
        const tbody = document.getElementById('sales-tbody');
        tbody.innerHTML = '';
        
        sales.forEach(sale => {
            const row = document.createElement('tr');
            row.innerHTML = `
                <td>${sale.id}</td>
                <td>${sale.car_brand} ${sale.car_model}</td>
                <td>${sale.customer_name}</td>
                <td>${sale.sale_date}</td>
                <td>$${sale.sale_price.toLocaleString()}</td>
                <td>${sale.payment_mode}</td>
            `;
            tbody.appendChild(row);
        });
    } catch (error) {
        console.error('Error loading sales:', error);
    }
}

async function recordSale(event) {
    event.preventDefault();
    
    const data = {
        customer_id: document.getElementById('sale-customer-id').value,
        car_id: document.getElementById('sale-car-id').value,
        sale_price: document.getElementById('sale-price').value,
        payment_mode: document.getElementById('sale-payment-mode').value
    };
    
    try {
        
        const response = await fetch('/api/sales', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(data)
        });
        
        const result = await response.json();
        alert(result.message);
        
        if (result.success) {
            loadSales();
            event.target.reset();
        }
    } catch (error) {
        console.error('Error recording sale:', error);
        alert('Failed to record sale');
    }
}

// Loan Calculator
let pieChart = null;
let lineChart = null;

async function calculateEMI() {
    const data = {
        car_price: parseFloat(document.getElementById('calc-car-price').value),
        down_payment: parseFloat(document.getElementById('calc-down-payment').value),
        interest_rate: parseFloat(document.getElementById('calc-interest-rate').value),
        tenure_months: parseInt(document.getElementById('calc-tenure').value)
    };
    
    try {
        const response = await fetch('/api/loans/calculate', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(data)
        });
        
        const result = await response.json();
        
        if (result.success) {
            const loan = result.loan_details;
            const resultsDiv = document.getElementById('emi-results');
            resultsDiv.innerHTML = `
                <h3 style="margin-bottom: 20px; color: #2c3e50;">Loan Details</h3>
                <div class="emi-detail">
                    <h4>Car Price</h4>
                    <p>$${loan.car_price.toLocaleString()}</p>
                </div>
                <div class="emi-detail">
                    <h4>Down Payment</h4>
                    <p>$${loan.down_payment.toLocaleString()}</p>
                </div>
                <div class="emi-detail">
                    <h4>Loan Amount</h4>
                    <p>$${loan.principal.toLocaleString()}</p>
                </div>
                <div class="emi-detail" style="border-left-color: #43e97b;">
                    <h4>Monthly EMI</h4>
                    <p style="color: #43e97b; font-size: 28px;">$${loan.emi.toLocaleString()}</p>
                </div>
                <div class="emi-detail">
                    <h4>Total Interest</h4>
                    <p>$${loan.total_interest.toLocaleString()}</p>
                </div>
                <div class="emi-detail">
                    <h4>Total Amount Payable</h4>
                    <p>$${loan.total_amount.toLocaleString()}</p>
                </div>
            `;
            
            // Show charts section
            document.getElementById('loan-charts').style.display = 'block';
            
            // Update insights
            updateLoanInsights(loan);
            
            // Create charts
            createPaymentPieChart(loan);
            createPaymentLineChart(loan);
            
            // Generate amortization schedule
            generateAmortizationSchedule(loan);
            
        } else {
            alert(result.message);
        }
    } catch (error) {
        console.error('Error calculating EMI:', error);
        alert('Failed to calculate EMI');
    }
}

function updateLoanInsights(loan) {
    // Effective interest rate (same as annual)
    document.getElementById('effective-rate').textContent = loan.rate + '%';
    
    // Interest as percentage of total payment
    const interestPercent = (loan.total_interest / loan.total_amount * 100).toFixed(1);
    document.getElementById('interest-percentage').textContent = interestPercent + '%';
    
    // Loan duration in years and months
    const years = Math.floor(loan.tenure / 12);
    const months = loan.tenure % 12;
    let durationText = '';
    if (years > 0) durationText += years + ' year' + (years > 1 ? 's' : '');
    if (months > 0) durationText += (years > 0 ? ' ' : '') + months + ' month' + (months > 1 ? 's' : '');
    document.getElementById('loan-duration').textContent = durationText;
    
    // Down payment percentage
    const downPaymentPercent = (loan.down_payment / loan.car_price * 100).toFixed(1);
    document.getElementById('down-payment-percent').textContent = downPaymentPercent + '%';
}

function createPaymentPieChart(loan) {
    const ctx = document.getElementById('paymentPieChart');
    
    // Destroy existing chart if any
    if (pieChart) {
        pieChart.destroy();
    }
    
    pieChart = new Chart(ctx, {
        type: 'pie',
        data: {
            labels: ['Principal Amount', 'Interest Amount', 'Down Payment'],
            datasets: [{
                data: [loan.principal, loan.total_interest, loan.down_payment],
                backgroundColor: [
                    'rgba(102, 126, 234, 0.8)',
                    'rgba(245, 87, 108, 0.8)',
                    'rgba(67, 233, 123, 0.8)'
                ],
                borderColor: [
                    'rgba(102, 126, 234, 1)',
                    'rgba(245, 87, 108, 1)',
                    'rgba(67, 233, 123, 1)'
                ],
                borderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    position: 'bottom',
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            let label = context.label || '';
                            if (label) {
                                label += ': ';
                            }
                            label += '$' + context.parsed.toLocaleString();
                            const total = context.dataset.data.reduce((a, b) => a + b, 0);
                            const percentage = ((context.parsed / total) * 100).toFixed(1);
                            label += ' (' + percentage + '%)';
                            return label;
                        }
                    }
                }
            }
        }
    });
}

function createPaymentLineChart(loan) {
    const ctx = document.getElementById('paymentLineChart');
    
    // Destroy existing chart if any
    if (lineChart) {
        lineChart.destroy();
    }
    
    // Calculate monthly breakdown
    const monthlyRate = loan.rate / (12 * 100);
    let balance = loan.principal;
    const principalData = [];
    const interestData = [];
    const months = [];
    
    // Sample every 6 months for readability
    for (let month = 0; month <= loan.tenure; month += 6) {
        if (month === 0) {
            months.push('Start');
            principalData.push(0);
            interestData.push(0);
        } else {
            months.push('M' + month);
            // Calculate cumulative principal and interest paid
            let tempBalance = loan.principal;
            let totalPrincipal = 0;
            let totalInterest = 0;
            
            for (let m = 1; m <= month && m <= loan.tenure; m++) {
                const interest = tempBalance * monthlyRate;
                const principal = loan.emi - interest;
                totalPrincipal += principal;
                totalInterest += interest;
                tempBalance -= principal;
            }
            
            principalData.push(totalPrincipal);
            interestData.push(totalInterest);
        }
    }
    
    lineChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: months,
            datasets: [{
                label: 'Principal Paid',
                data: principalData,
                borderColor: 'rgba(102, 126, 234, 1)',
                backgroundColor: 'rgba(102, 126, 234, 0.1)',
                fill: true,
                tension: 0.4
            }, {
                label: 'Interest Paid',
                data: interestData,
                borderColor: 'rgba(245, 87, 108, 1)',
                backgroundColor: 'rgba(245, 87, 108, 0.1)',
                fill: true,
                tension: 0.4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    position: 'bottom',
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            let label = context.dataset.label || '';
                            if (label) {
                                label += ': ';
                            }
                            label += '$' + context.parsed.y.toLocaleString(undefined, {maximumFractionDigits: 2});
                            return label;
                        }
                    }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        callback: function(value) {
                            return '$' + value.toLocaleString();
                        }
                    }
                }
            }
        }
    });
}

function generateAmortizationSchedule(loan) {
    const tbody = document.getElementById('amortization-tbody');
    tbody.innerHTML = '';
    
    const monthlyRate = loan.rate / (12 * 100);
    let balance = loan.principal;
    
    // Show first 12 months
    const displayMonths = Math.min(12, loan.tenure);
    
    for (let month = 1; month <= displayMonths; month++) {
        const interest = balance * monthlyRate;
        const principal = loan.emi - interest;
        balance -= principal;
        
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${month}</td>
            <td>$${loan.emi.toLocaleString(undefined, {maximumFractionDigits: 2})}</td>
            <td>$${principal.toLocaleString(undefined, {maximumFractionDigits: 2})}</td>
            <td>$${interest.toLocaleString(undefined, {maximumFractionDigits: 2})}</td>
            <td>$${Math.max(0, balance).toLocaleString(undefined, {maximumFractionDigits: 2})}</td>
        `;
        tbody.appendChild(row);
    }
    
    // Add summary row if more than 12 months
    if (loan.tenure > 12) {
        const row = document.createElement('tr');
        row.style.fontStyle = 'italic';
        row.style.background = '#f8f9fa';
        row.innerHTML = `
            <td colspan="5" style="text-align: center;">
                ... ${loan.tenure - 12} more months (View full schedule by scrolling)
            </td>
        `;
        tbody.appendChild(row);
    }
}

async function loadLoans() {
    try {
        const response = await fetch('/api/loans');
        const loans = await response.json();
        
        const tbody = document.getElementById('loans-tbody');
        tbody.innerHTML = '';
        
        loans.forEach(loan => {
            const row = document.createElement('tr');
            row.innerHTML = `
                <td>${loan.id}</td>
                <td>${loan.customer_name}</td>
                <td>${loan.car_brand} ${loan.car_model}</td>
                <td>$${loan.loan_amount.toLocaleString()}</td>
                <td>${loan.tenure_months} months</td>
                <td>$${loan.emi_amount.toLocaleString()}</td>
                <td>${loan.interest_rate}%</td>
                <td>${loan.loan_date}</td>
                <td><span class="status-available">${loan.status}</span></td>
                <td>
                    <button class="action-btn" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white;" 
                            onclick="trackLoan(${loan.id}, '${loan.customer_name}', '${loan.car_brand} ${loan.car_model}', 
                                    ${loan.loan_amount}, ${loan.tenure_months}, ${loan.emi_amount}, 
                                    ${loan.interest_rate}, '${loan.loan_date}')">
                        <i class="fas fa-chart-line"></i> Track
                    </button>
                </td>
            `;
            tbody.appendChild(row);
        });
    } catch (error) {
        console.error('Error loading loans:', error);
    }
}

async function loadLoanSummary() {
    try {
        const response = await fetch('/api/loans/summary');
        const summary = await response.json();
        
        const container = document.getElementById('loan-summary');
        container.innerHTML = `
            <div class="summary-card">
                <h4>Total Loans</h4>
                <p>${summary.total_loans}</p>
            </div>
            <div class="summary-card">
                <h4>Total Loan Amount</h4>
                <p>$${summary.total_loan_amount.toLocaleString()}</p>
            </div>
            <div class="summary-card">
                <h4>Total Interest</h4>
                <p>$${summary.total_interest.toLocaleString()}</p>
            </div>
            <div class="summary-card">
                <h4>Average Tenure</h4>
                <p>${summary.average_tenure} months</p>
            </div>
        `;
    } catch (error) {
        console.error('Error loading loan summary:', error);
    }
}

async function recordLoan(event) {
    event.preventDefault();
    
    const data = {
        customer_id: document.getElementById('loan-customer-id').value,
        car_id: document.getElementById('loan-car-id').value,
        loan_amount: document.getElementById('loan-amount').value,
        down_payment: document.getElementById('loan-down-payment').value,
        interest_rate: document.getElementById('loan-interest-rate').value,
        tenure_months: document.getElementById('loan-tenure').value
    };
    
    try {
        
        const response = await fetch('/api/loans', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(data)
        });
        
        const result = await response.json();
        
        if (result.success) {
            alert(`${result.message}\nMonthly EMI: $${result.emi.toLocaleString()}`);
            loadLoans();
            loadLoanSummary();
            event.target.reset();
        } else {
            alert(result.message);
        }
    } catch (error) {
        console.error('Error recording loan:', error);
        alert('Failed to record loan');
    }
}

// Reports
let salesByBrandChart = null;
let revenueByBrandChart = null;
let salesTrendChart = null;
let paymentModesChart = null;
let priceRangeChart = null;

async function loadReports() {
    console.log('Loading reports page...');
    try {
        console.log('Fetching data from API endpoints...');
        const [salesResponse, carsResponse, customersResponse, analyticsResponse] = await Promise.all([
            fetch('/api/reports/sales'),
            fetch('/api/cars'),
            fetch('/api/customers'),
            fetch('/api/reports/analytics')
        ]);
        
        console.log('API responses received, parsing JSON...');
        const salesReport = await salesResponse.json();
        const cars = await carsResponse.json();
        const customers = await customersResponse.json();
        const analytics = await analyticsResponse.json();
        
        console.log('Sales Report:', salesReport);
        console.log('Cars:', cars.length, 'cars');
        console.log('Customers:', customers.length, 'customers');
        console.log('Analytics:', analytics);
        
        // Basic Stats
        console.log('Updating basic stats...');
        document.getElementById('report-total-sales').textContent = salesReport.total_sales;
        document.getElementById('report-total-revenue').textContent = `$${salesReport.total_revenue.toLocaleString()}`;
        document.getElementById('report-total-cars').textContent = cars.length;
        document.getElementById('report-available-cars').textContent = cars.filter(c => c.status === 'Available').length;
        document.getElementById('report-total-customers').textContent = customers.length;
        
        // Loan Stats
        const loanStats = analytics.loan_stats;
        document.getElementById('report-active-loans').textContent = loanStats.active_loans || 0;
        document.getElementById('report-total-loaned').textContent = `$${(loanStats.total_loaned || 0).toLocaleString()}`;
        
        // Inventory Insights
        const invStats = analytics.inventory_stats;
        document.getElementById('inv-total').textContent = `${invStats.total || 0} cars`;
        document.getElementById('inv-available').textContent = `${invStats.available || 0} cars`;
        document.getElementById('inv-avg-price').textContent = `$${(invStats.avg_price || 0).toLocaleString(undefined, {maximumFractionDigits: 0})}`;
        document.getElementById('inv-price-range').textContent = `$${(invStats.min_price || 0).toLocaleString()} - $${(invStats.max_price || 0).toLocaleString()}`;
        
        // Loan Portfolio Insights
        document.getElementById('loan-total').textContent = loanStats.total_loans || 0;
        document.getElementById('loan-active').textContent = loanStats.active_loans || 0;
        document.getElementById('loan-avg').textContent = `$${(loanStats.avg_loan || 0).toLocaleString(undefined, {maximumFractionDigits: 0})}`;
        document.getElementById('loan-interest').textContent = `${(loanStats.avg_interest || 0).toFixed(2)}%`;
        
        // Top Customers Table
        const topCustomersBody = document.getElementById('top-customers-tbody');
        topCustomersBody.innerHTML = '';
        analytics.top_customers.forEach((customer, index) => {
            const row = document.createElement('tr');
            row.innerHTML = `
                <td><strong>#${index + 1}</strong></td>
                <td>${customer.name}</td>
                <td>${customer.purchases}</td>
                <td>$${customer.spent.toLocaleString()}</td>
            `;
            topCustomersBody.appendChild(row);
        });
        
        // Popular Models List
        const popularModelsList = document.getElementById('popular-models-list');
        popularModelsList.innerHTML = '';
        if (analytics.popular_models.length === 0) {
            popularModelsList.innerHTML = '<p style="color: #95a5a6; text-align: center;">No sales data available</p>';
        } else {
            analytics.popular_models.forEach((model, index) => {
                const item = document.createElement('div');
                item.style.cssText = 'padding: 12px; margin-bottom: 10px; background: #f8f9fa; border-radius: 8px; display: flex; justify-content: space-between; align-items: center;';
                item.innerHTML = `
                    <div>
                        <strong style="color: #2c3e50;">#${index + 1} ${model.brand} ${model.model}</strong>
                    </div>
                    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 5px 15px; border-radius: 20px; font-weight: bold;">
                        ${model.count} sales
                    </div>
                `;
                popularModelsList.appendChild(item);
            });
        }
        
        // Render Charts
        console.log('Rendering charts...');
        renderSalesByBrandChart(analytics.sales_by_brand);
        renderRevenueByBrandChart(analytics.sales_by_brand);
        renderSalesTrendChart(analytics.sales_trend);
        renderPaymentModesChart(analytics.payment_modes);
        renderPriceRangeChart(analytics.price_ranges);
        
        console.log('✓ Reports page loaded successfully!');
    } catch (error) {
        console.error('Error loading reports:', error);
        console.error('Error stack:', error.stack);
        alert('Error loading reports: ' + error.message + '\n\nCheck browser console (F12) for details.');
    }
}

function renderSalesByBrandChart(salesByBrand) {
    const ctx = document.getElementById('salesByBrandChart').getContext('2d');
    
    if (salesByBrandChart) {
        salesByBrandChart.destroy();
    }
    
    if (salesByBrand.length === 0) {
        ctx.font = '14px Arial';
        ctx.fillStyle = '#95a5a6';
        ctx.textAlign = 'center';
        ctx.fillText('No sales data available', ctx.canvas.width / 2, ctx.canvas.height / 2);
        return;
    }
    
    salesByBrandChart = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: salesByBrand.map(b => b.brand),
            datasets: [{
                data: salesByBrand.map(b => b.sales),
                backgroundColor: [
                    '#667eea', '#764ba2', '#f093fb', '#f5576c',
                    '#4facfe', '#00f2fe', '#43e97b', '#38f9d7'
                ]
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    position: 'bottom'
                }
            }
        }
    });
}

function renderRevenueByBrandChart(salesByBrand) {
    const ctx = document.getElementById('revenueByBrandChart').getContext('2d');
    
    if (revenueByBrandChart) {
        revenueByBrandChart.destroy();
    }
    
    if (salesByBrand.length === 0) {
        ctx.font = '14px Arial';
        ctx.fillStyle = '#95a5a6';
        ctx.textAlign = 'center';
        ctx.fillText('No revenue data available', ctx.canvas.width / 2, ctx.canvas.height / 2);
        return;
    }
    
    revenueByBrandChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: salesByBrand.map(b => b.brand),
            datasets: [{
                label: 'Revenue',
                data: salesByBrand.map(b => b.revenue),
                backgroundColor: 'rgba(67, 233, 123, 0.8)',
                borderColor: 'rgba(67, 233, 123, 1)',
                borderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    display: false
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        callback: function(value) {
                            return '$' + value.toLocaleString();
                        }
                    }
                }
            }
        }
    });
}

function renderSalesTrendChart(salesTrend) {
    const ctx = document.getElementById('salesTrendChart').getContext('2d');
    
    if (salesTrendChart) {
        salesTrendChart.destroy();
    }
    
    if (salesTrend.length === 0) {
        ctx.font = '14px Arial';
        ctx.fillStyle = '#95a5a6';
        ctx.textAlign = 'center';
        ctx.fillText('No trend data available', ctx.canvas.width / 2, ctx.canvas.height / 2);
        return;
    }
    
    salesTrendChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: salesTrend.map(t => t.month),
            datasets: [{
                label: 'Sales',
                data: salesTrend.map(t => t.sales),
                borderColor: '#667eea',
                backgroundColor: 'rgba(102, 126, 234, 0.1)',
                tension: 0.4,
                fill: true
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    display: false
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        stepSize: 1
                    }
                }
            }
        }
    });
}

function renderPaymentModesChart(paymentModes) {
    const ctx = document.getElementById('paymentModesChart').getContext('2d');
    
    if (paymentModesChart) {
        paymentModesChart.destroy();
    }
    
    if (paymentModes.length === 0) {
        ctx.font = '14px Arial';
        ctx.fillStyle = '#95a5a6';
        ctx.textAlign = 'center';
        ctx.fillText('No payment data available', ctx.canvas.width / 2, ctx.canvas.height / 2);
        return;
    }
    
    paymentModesChart = new Chart(ctx, {
        type: 'pie',
        data: {
            labels: paymentModes.map(p => p.mode || 'Not Specified'),
            datasets: [{
                data: paymentModes.map(p => p.count),
                backgroundColor: [
                    '#4facfe', '#f093fb', '#43e97b', '#f5576c'
                ]
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    position: 'bottom'
                }
            }
        }
    });
}

function renderPriceRangeChart(priceRanges) {
    const ctx = document.getElementById('priceRangeChart').getContext('2d');
    
    if (priceRangeChart) {
        priceRangeChart.destroy();
    }
    
    if (priceRanges.length === 0) {
        ctx.font = '14px Arial';
        ctx.fillStyle = '#95a5a6';
        ctx.textAlign = 'center';
        ctx.fillText('No price range data available', ctx.canvas.width / 2, ctx.canvas.height / 2);
        return;
    }
    
    priceRangeChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: priceRanges.map(p => p.range),
            datasets: [{
                label: 'Cars',
                data: priceRanges.map(p => p.count),
                backgroundColor: [
                    'rgba(67, 233, 123, 0.8)',
                    'rgba(79, 172, 254, 0.8)',
                    'rgba(240, 147, 251, 0.8)',
                    'rgba(245, 87, 108, 0.8)'
                ],
                borderWidth: 2,
                borderColor: [
                    'rgba(67, 233, 123, 1)',
                    'rgba(79, 172, 254, 1)',
                    'rgba(240, 147, 251, 1)',
                    'rgba(245, 87, 108, 1)'
                ]
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    display: false
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        stepSize: 1
                    }
                }
            }
        }
    });
}

// Tabs
function showTab(tabId) {
    document.querySelectorAll('.tab-content').forEach(tab => tab.classList.remove('active'));
    document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
    
    document.getElementById(tabId).classList.add('active');
    event.target.classList.add('active');
}

// Modal
function closeModal(modalId) {
    document.getElementById(modalId).style.display = 'none';
}

window.onclick = function(event) {
    if (event.target.classList.contains('modal')) {
        event.target.style.display = 'none';
    }
}

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    loadDashboard();
});

// Loan Progress Tracker
let repaymentPieChart = null;
let paymentBreakdownChart = null;

function trackLoan(loanId, customerName, carInfo, loanAmount, tenureMonths, emiAmount, interestRate, loanDate) {
    // Store loan ID for payment recording
    document.getElementById('current-loan-id').value = loanId;
    
    // Set default payment date to today
    document.getElementById('payment-date').valueAsDate = new Date();
    
    // Set default payment amount to EMI
    document.getElementById('payment-amount').value = emiAmount;
    
    // Load actual payment data from database
    loadLoanPayments(loanId, customerName, carInfo, loanAmount, tenureMonths, emiAmount, interestRate, loanDate);
}

async function loadLoanPayments(loanId, customerName, carInfo, loanAmount, tenureMonths, emiAmount, interestRate, loanDate) {
    try {
        const response = await fetch(`/api/loans/${loanId}/payments`);
        const payments = await response.json();
        
        // Calculate progress based on actual payments
        const loanStartDate = new Date(loanDate);
        const currentDate = new Date();
        
        const monthlyRate = interestRate / (12 * 100);
        const totalAmount = emiAmount * tenureMonths;
        
        // Calculate from actual payments
        let totalPaid = 0;
        let totalPrincipalPaid = 0;
        let totalInterestPaid = 0;
        let balance = loanAmount;
        let paymentsCount = payments.length;
        
        if (payments.length > 0) {
            payments.forEach(payment => {
                totalPaid += payment.amount_paid;
                totalPrincipalPaid += payment.principal_paid;
                totalInterestPaid += payment.interest_paid;
            });
            // Use last payment's balance
            balance = payments[payments.length - 1].balance_remaining;
        }
        
        const amountRemaining = totalAmount - totalPaid;
        const monthsRemaining = Math.max(0, tenureMonths - paymentsCount);
        
        // Calculate expected months elapsed
        const monthsElapsed = Math.max(0, Math.floor(
            (currentDate.getTime() - loanStartDate.getTime()) / (1000 * 60 * 60 * 24 * 30)
        ));
        
        // Update modal content
        document.getElementById('track-customer-name').textContent = customerName;
        document.getElementById('track-car-info').textContent = carInfo;
        document.getElementById('track-loan-date').textContent = `Loan started: ${loanDate}`;
        
        document.getElementById('track-paid').textContent = `$${totalPaid.toLocaleString(undefined, {maximumFractionDigits: 2})}`;
        document.getElementById('track-remaining').textContent = `$${amountRemaining.toLocaleString(undefined, {maximumFractionDigits: 2})}`;
        document.getElementById('track-months-completed').textContent = `${paymentsCount} / ${tenureMonths}`;
        document.getElementById('track-months-remaining').textContent = monthsRemaining;
        
        // Progress bar
        const progressPercent = (paymentsCount / tenureMonths * 100).toFixed(1);
        document.getElementById('progress-bar').style.width = progressPercent + '%';
        document.getElementById('progress-bar').textContent = progressPercent + '%';
        document.getElementById('progress-text').textContent = 
            `${paymentsCount} of ${tenureMonths} payments completed`;
        
        // Calculate remaining principal and interest
        let remainingPrincipal = balance;
        let futureInterest = 0;
        let tempBalance = balance;
        for (let month = paymentsCount + 1; month <= tenureMonths; month++) {
            const interest = tempBalance * monthlyRate;
            futureInterest += interest;
            const principal = emiAmount - interest;
            tempBalance -= principal;
        }
        
        // Payment status
        const statusInfo = document.getElementById('payment-status-info');
        const isOverdue = monthsElapsed > paymentsCount && paymentsCount < tenureMonths;
        const paymentStatus = paymentsCount >= tenureMonths ? 'Completed' : 
                             isOverdue ? 'Overdue' : 'Active';
        
        statusInfo.innerHTML = `
            <div style="display: flex; justify-content: space-between; margin-bottom: 10px;">
                <span><strong>Status:</strong></span>
                <span style="color: ${paymentStatus === 'Completed' ? '#43e97b' : 
                                     paymentStatus === 'Overdue' ? '#f5576c' : '#667eea'}; 
                             font-weight: bold;">${paymentStatus}</span>
            </div>
            <div style="display: flex; justify-content: space-between; margin-bottom: 10px;">
                <span><strong>Monthly EMI:</strong></span>
                <span>$${emiAmount.toLocaleString(undefined, {maximumFractionDigits: 2})}</span>
            </div>
            <div style="display: flex; justify-content: space-between; margin-bottom: 10px;">
                <span><strong>Payments Made:</strong></span>
                <span>${paymentsCount} of ${tenureMonths}</span>
            </div>
            <div style="display: flex; justify-content: space-between; margin-bottom: 10px;">
                <span><strong>Next Payment Due:</strong></span>
                <span>${paymentsCount < tenureMonths ? 
                       new Date(loanStartDate.getTime() + (paymentsCount + 1) * 30 * 24 * 60 * 60 * 1000).toLocaleDateString() : 
                       'Loan Completed'}</span>
            </div>
            <div style="display: flex; justify-content: space-between;">
                <span><strong>Total Loan Amount:</strong></span>
                <span>$${totalAmount.toLocaleString(undefined, {maximumFractionDigits: 2})}</span>
            </div>
            ${isOverdue ? `
            <div style="margin-top: 15px; padding: 10px; background: #fff3cd; border-left: 4px solid #ffc107; border-radius: 5px;">
                <strong style="color: #856404;">⚠️ Payment Overdue</strong>
                <p style="margin: 5px 0 0 0; color: #856404; font-size: 14px;">
                    ${monthsElapsed - paymentsCount} payment(s) overdue
                </p>
            </div>
            ` : ''}
        `;
        
        // Load payment history
        loadPaymentHistory(payments);
        
        // Create charts
        createRepaymentPieChart(totalPaid, amountRemaining);
        createPaymentBreakdownChart(totalPrincipalPaid, totalInterestPaid, remainingPrincipal, futureInterest);
        
        // Auto-calculate principal and interest for new payment
        document.getElementById('payment-amount').addEventListener('input', function() {
            const paymentAmount = parseFloat(this.value) || 0;
            const interest = balance * monthlyRate;
            const principal = paymentAmount - interest;
            
            document.getElementById('payment-interest').value = interest.toFixed(2);
            document.getElementById('payment-principal').value = principal.toFixed(2);
        });
        
        // Trigger initial calculation
        const interest = balance * monthlyRate;
        const principal = emiAmount - interest;
        document.getElementById('payment-interest').value = interest.toFixed(2);
        document.getElementById('payment-principal').value = principal.toFixed(2);
        
        // Show modal
        document.getElementById('loan-track-modal').style.display = 'block';
        
    } catch (error) {
        console.error('Error loading loan payments:', error);
        alert('Failed to load loan payment details');
    }
}

function loadPaymentHistory(payments) {
    const tbody = document.getElementById('payment-history-tbody');
    tbody.innerHTML = '';
    
    if (payments.length === 0) {
        tbody.innerHTML = '<tr><td colspan="6" style="text-align: center; color: #95a5a6;">No payments recorded yet</td></tr>';
        return;
    }
    
    payments.forEach(payment => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${payment.payment_date}</td>
            <td>$${payment.amount_paid.toLocaleString(undefined, {maximumFractionDigits: 2})}</td>
            <td>$${payment.principal_paid.toLocaleString(undefined, {maximumFractionDigits: 2})}</td>
            <td>$${payment.interest_paid.toLocaleString(undefined, {maximumFractionDigits: 2})}</td>
            <td>$${payment.balance_remaining.toLocaleString(undefined, {maximumFractionDigits: 2})}</td>
            <td><span class="status-available">${payment.payment_status}</span></td>
        `;
        tbody.appendChild(row);
    });
}

function showRecordPaymentForm() {
    document.getElementById('payment-form-container').style.display = 'block';
    document.getElementById('payment-date').focus();
}

function hideRecordPaymentForm() {
    document.getElementById('payment-form-container').style.display = 'none';
    document.getElementById('payment-notes').value = '';
}

async function recordPayment(event) {
    event.preventDefault();
    
    const loanId = document.getElementById('current-loan-id').value;
    const paymentDate = document.getElementById('payment-date').value;
    const amountPaid = parseFloat(document.getElementById('payment-amount').value);
    const principalPaid = parseFloat(document.getElementById('payment-principal').value);
    const interestPaid = parseFloat(document.getElementById('payment-interest').value);
    const notes = document.getElementById('payment-notes').value;
    
    // Get current balance from last payment or calculate
    try {
        const paymentsResponse = await fetch(`/api/loans/${loanId}/payments`);
        const payments = await paymentsResponse.json();
        
        const loanResponse = await fetch(`/api/loans/${loanId}`);
        const loan = await loanResponse.json();
        
        let currentBalance = loan.loan_amount;
        if (payments.length > 0) {
            currentBalance = payments[payments.length - 1].balance_remaining;
        }
        
        const newBalance = currentBalance - principalPaid;
        
        const data = {
            payment_date: paymentDate,
            amount_paid: amountPaid,
            principal_paid: principalPaid,
            interest_paid: interestPaid,
            balance_remaining: Math.max(0, newBalance),
            payment_status: 'Paid',
            notes: notes
        };
        
        const response = await fetch(`/api/loans/${loanId}/payments`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(data)
        });
        
        const result = await response.json();
        
        if (result.success) {
            alert('Payment recorded successfully!');
            hideRecordPaymentForm();
            
            // Reload the tracker with updated data
            const loan = await (await fetch(`/api/loans/${loanId}`)).json();
            trackLoan(
                loan.loan_id,
                loan.customer_name,
                `${loan.car_brand} ${loan.car_model}`,
                loan.loan_amount,
                loan.tenure_months,
                loan.emi_amount,
                loan.interest_rate,
                loan.loan_date
            );
        } else {
            alert('Failed to record payment: ' + result.message);
        }
    } catch (error) {
        console.error('Error recording payment:', error);
        alert('Failed to record payment');
    }
}

function createRepaymentPieChart(paid, remaining) {
    const ctx = document.getElementById('repaymentPieChart');
    
    if (repaymentPieChart) {
        repaymentPieChart.destroy();
    }
    
    repaymentPieChart = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: ['Amount Paid', 'Amount Remaining'],
            datasets: [{
                data: [paid, remaining],
                backgroundColor: [
                    'rgba(67, 233, 123, 0.8)',
                    'rgba(236, 240, 241, 0.8)'
                ],
                borderColor: [
                    'rgba(67, 233, 123, 1)',
                    'rgba(149, 165, 166, 1)'
                ],
                borderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    position: 'bottom',
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            let label = context.label || '';
                            if (label) {
                                label += ': ';
                            }
                            label += '$' + context.parsed.toLocaleString(undefined, {maximumFractionDigits: 2});
                            const total = context.dataset.data.reduce((a, b) => a + b, 0);
                            const percentage = ((context.parsed / total) * 100).toFixed(1);
                            label += ' (' + percentage + '%)';
                            return label;
                        }
                    }
                }
            }
        }
    });
}

function createPaymentBreakdownChart(principalPaid, interestPaid, principalRemaining, interestRemaining) {
    const ctx = document.getElementById('paymentBreakdownChart');
    
    if (paymentBreakdownChart) {
        paymentBreakdownChart.destroy();
    }
    
    paymentBreakdownChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: ['Principal', 'Interest'],
            datasets: [{
                label: 'Paid',
                data: [principalPaid, interestPaid],
                backgroundColor: 'rgba(67, 233, 123, 0.8)',
                borderColor: 'rgba(67, 233, 123, 1)',
                borderWidth: 2
            }, {
                label: 'Remaining',
                data: [principalRemaining, interestRemaining],
                backgroundColor: 'rgba(245, 87, 108, 0.8)',
                borderColor: 'rgba(245, 87, 108, 1)',
                borderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    position: 'bottom',
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            let label = context.dataset.label || '';
                            if (label) {
                                label += ': ';
                            }
                            label += '$' + context.parsed.y.toLocaleString(undefined, {maximumFractionDigits: 2});
                            return label;
                        }
                    }
                }
            },
            scales: {
                x: {
                    stacked: false,
                },
                y: {
                    stacked: false,
                    beginAtZero: true,
                    ticks: {
                        callback: function(value) {
                            return '$' + value.toLocaleString();
                        }
                    }
                }
            }
        }
    });
}
