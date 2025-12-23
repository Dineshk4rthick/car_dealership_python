"""
Car Showroom Management System - Web Application
Modern web interface using Flask, HTML, CSS, JavaScript
"""

from flask import Flask, render_template, request, jsonify
from database import Database
from car_manager import CarManager
from customer_manager import CustomerManager
from sales_manager import SalesManager
from loan_manager import LoanManager
from data_structures import Queue, Stack, BinarySearchTree, bubble_sort
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['SECRET_KEY'] = 'car-showroom-secret-key-2025'
app.config['UPLOAD_FOLDER'] = 'static/images/cars'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Initialize components
db = Database()
car_manager = CarManager(db)
customer_manager = CustomerManager(db)
sales_manager = SalesManager(db)
loan_manager = LoanManager(db)

# Initialize data structures
booking_queue = Queue()
recent_sales_stack = Stack()

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/api-test')
def api_test():
    """API diagnostic page"""
    return render_template('api_test.html')

# ============ CAR MANAGEMENT ROUTES ============

@app.route('/api/cars', methods=['GET'])
def get_cars():
    """Get all cars"""
    cars = db.get_all_cars()
    cars_list = []
    for car in cars:
        cars_list.append({
            'id': car[0],
            'brand': car[1],
            'model': car[2],
            'year': car[3],
            'price': car[4],
            'color': car[5],
            'quantity': car[6],
            'status': car[7],
            'image_url': car[8] if len(car) > 8 else None
        })
    return jsonify(cars_list)

@app.route('/api/cars/<int:car_id>', methods=['GET'])
def get_car(car_id):
    """Get specific car"""
    car = db.get_car_by_id(car_id)
    if car:
        return jsonify({
            'id': car[0],
            'brand': car[1],
            'model': car[2],
            'year': car[3],
            'price': car[4],
            'color': car[5],
            'quantity': car[6],
            'status': car[7],
            'image_url': car[8] if len(car) > 8 else None
        })
    return jsonify({'error': 'Car not found'}), 404

@app.route('/api/cars', methods=['POST'])
def add_car():
    """Add new car with image upload"""
    try:
        # Get form data
        brand = request.form.get('brand')
        model = request.form.get('model')
        year = int(request.form.get('year'))
        price = float(request.form.get('price'))
        color = request.form.get('color')
        quantity = int(request.form.get('quantity', 1))
        
        # Handle image upload
        image_url = None
        if 'image' in request.files:
            file = request.files['image']
            if file and file.filename != '' and allowed_file(file.filename):
                # Create safe filename with brand and model
                filename = secure_filename(f"{brand.lower()}_{model.lower()}.{file.filename.rsplit('.', 1)[1].lower()}")
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                
                # Ensure upload directory exists
                os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
                
                # Save file
                file.save(filepath)
                image_url = f'/static/images/cars/{filename}'
        
        # Add car to database
        success, message = db.add_car(brand, model, year, price, color, quantity, image_url)
        return jsonify({'success': success, 'message': message})
    
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'})

@app.route('/api/cars/<int:car_id>', methods=['PUT'])
def update_car(car_id):
    """Update car"""
    data = request.json
    success, message = db.update_car(
        car_id, data['brand'], data['model'], int(data['year']),
        float(data['price']), data['color'], int(data['quantity']),
        data.get('image_url')
    )
    return jsonify({'success': success, 'message': message})

@app.route('/api/cars/<int:car_id>', methods=['DELETE'])
def delete_car(car_id):
    """Delete car"""
    success, message = db.delete_car(car_id)
    return jsonify({'success': success, 'message': message})

@app.route('/api/cars/search', methods=['GET'])
def search_cars():
    """Search cars"""
    keyword = request.args.get('keyword', '')
    cars = db.search_cars(keyword)
    cars_list = []
    for car in cars:
        cars_list.append({
            'id': car[0],
            'brand': car[1],
            'model': car[2],
            'year': car[3],
            'price': car[4],
            'color': car[5],
            'quantity': car[6],
            'status': car[7]
        })
    return jsonify(cars_list)

@app.route('/api/cars/search-price-range', methods=['GET'])
def search_price_range():
    """Search cars by price range using BST"""
    min_price = float(request.args.get('min', 0))
    max_price = float(request.args.get('max', 999999))
    
    # Build BST
    bst = BinarySearchTree()
    all_cars = db.get_all_cars()
    for car in all_cars:
        bst.insert(car[4], car)  # Insert with price as key
    
    # Search range
    result_cars = bst.search_range(min_price, max_price)
    cars_list = []
    for car in result_cars:
        cars_list.append({
            'id': car[0],
            'brand': car[1],
            'model': car[2],
            'year': car[3],
            'price': car[4],
            'color': car[5],
            'quantity': car[6],
            'status': car[7],
            'image_url': car[8] if len(car) > 8 else 'https://via.placeholder.com/400x300/667eea/ffffff?text=Car+Image',
            'mileage': car[9] if len(car) > 9 else 0
        })
# ============ CUSTOMER MANAGEMENT ROUTES ============

@app.route('/api/customers', methods=['GET'])
def get_customers():
    """Get all customers"""
    customers = db.get_all_customers()
    customers_list = []
    for customer in customers:
        customers_list.append({
            'id': customer[0],
            'name': customer[1],
            'phone': customer[2],
            'email': customer[3],
            'address': customer[4]
        })
    return jsonify(customers_list)

@app.route('/api/customers', methods=['POST'])
def add_customer():
    """Add new customer"""
    data = request.json
    success, message = db.add_customer(
        data['name'], data['phone'], 
        data.get('email', ''), data.get('address', '')
    )
    return jsonify({'success': success, 'message': message})

@app.route('/api/customers/search', methods=['GET'])
def search_customer():
    """Search customer by phone"""
    phone = request.args.get('phone', '')
    customer = db.search_customer_by_phone(phone)
    if customer:
        return jsonify({
            'id': customer[0],
            'name': customer[1],
            'phone': customer[2],
            'email': customer[3],
            'address': customer[4]
        })
    return jsonify({'error': 'Customer not found'}), 404

# ============ SALES & BOOKING ROUTES ============

@app.route('/api/sales', methods=['GET'])
def get_sales():
    """Get all sales"""
    sales = db.get_all_sales()
    sales_list = []
    for sale in sales:
        sales_list.append({
            'id': sale[0],
            'car_brand': sale[1],
            'car_model': sale[2],
            'customer_name': sale[3],
            'sale_date': sale[4],
            'sale_price': sale[5],
            'payment_mode': sale[6]
        })
    return jsonify(sales_list)

@app.route('/api/sales', methods=['POST'])
def record_sale():
    """Record new sale"""
    data = request.json
    success, message = db.record_sale(
        int(data['car_id']), int(data['customer_id']),
        float(data['sale_price']), data['payment_mode']
    )
    
    if success:
        # Add to recent sales stack
        car = db.get_car_by_id(int(data['car_id']))
        customer = db.get_customer_by_id(int(data['customer_id']))
        if car and customer:
            recent_sales_stack.push({
                'car': f"{car[1]} {car[2]}",
                'customer': customer[1],
                'price': float(data['sale_price'])
            })
    
    return jsonify({'success': success, 'message': message})

@app.route('/api/booking-queue', methods=['GET'])
def get_booking_queue():
    """Get booking queue"""
    bookings = booking_queue.display()
    return jsonify(bookings)

@app.route('/api/booking-queue', methods=['POST'])
def add_to_queue():
    """Add to booking queue"""
    data = request.json
    booking_queue.enqueue({
        'customer_name': data['customer_name'],
        'customer_phone': data['customer_phone'],
        'car_preference': data['car_preference']
    })
    return jsonify({'success': True, 'message': 'Added to booking queue!'})

@app.route('/api/booking-queue/process', methods=['POST'])
def process_booking():
    """Process next booking"""
    if not booking_queue.is_empty():
        booking = booking_queue.dequeue()
        return jsonify({'success': True, 'booking': booking})
    return jsonify({'success': False, 'message': 'Queue is empty!'})

@app.route('/api/recent-sales', methods=['GET'])
def get_recent_sales():
    """Get recent sales from database"""
    # Get the 5 most recent sales from the database
    all_sales = db.get_all_sales()
    
    # Format the sales data (already ordered by date DESC from database)
    recent_sales = []
    for sale in all_sales[:5]:  # Get only the 5 most recent
        recent_sales.append({
            'id': sale[0],
            'car': f"{sale[1]} {sale[2]}",  # brand + model
            'customer': sale[3],
            'date': sale[4],
            'price': sale[5],
            'payment': sale[6]
        })
    
    return jsonify(recent_sales)

# ============ LOAN CALCULATOR ROUTES ============

@app.route('/api/loans/calculate', methods=['POST'])
def calculate_loan():
    """Calculate EMI"""
    data = request.json
    loan_details, message = loan_manager.calculate_loan_for_car(
        float(data['car_price']), float(data['down_payment']),
        float(data['interest_rate']), int(data['tenure_months'])
    )
    
    if loan_details:
        return jsonify({'success': True, 'loan_details': loan_details})
    return jsonify({'success': False, 'message': message})

@app.route('/api/loans', methods=['GET'])
def get_loans():
    """Get all loans"""
    loans = loan_manager.get_all_loans()
    loans_list = []
    for loan in loans:
        loans_list.append({
            'id': loan[0],
            'customer_name': loan[1],
            'car_brand': loan[2],
            'car_model': loan[3],
            'loan_amount': loan[4],
            'tenure_months': loan[5],
            'emi_amount': loan[6],
            'interest_rate': loan[7],
            'loan_date': loan[8],
            'status': loan[9]
        })
    return jsonify(loans_list)

@app.route('/api/loans', methods=['POST'])
def record_loan():
    """Record new loan"""
    data = request.json
    
    # Calculate EMI first
    emi_details = loan_manager.calculate_emi(
        float(data['loan_amount']), 
        float(data['interest_rate']), 
        int(data['tenure_months'])
    )
    
    if not emi_details:
        return jsonify({'success': False, 'message': 'Invalid loan parameters!'})
    
    success, message = loan_manager.record_loan(
        int(data['customer_id']), int(data['car_id']),
        float(data['loan_amount']), float(data['interest_rate']),
        int(data['tenure_months']), emi_details['emi'],
        float(data['down_payment'])
    )
    
    return jsonify({
        'success': success, 
        'message': message,
        'emi': emi_details['emi'] if success else None
    })

@app.route('/api/loans/summary', methods=['GET'])
def get_loan_summary():
    """Get loan summary"""
    summary = loan_manager.get_loan_summary()
    return jsonify(summary)

@app.route('/api/loans/<int:loan_id>', methods=['GET'])
def get_loan_details(loan_id):
    """Get specific loan details"""
    loan = db.get_loan_by_id(loan_id)
    if loan:
        return jsonify({
            'loan_id': loan[0],
            'customer_id': loan[1],
            'car_id': loan[2],
            'loan_amount': loan[3],
            'interest_rate': loan[4],
            'tenure_months': loan[5],
            'emi_amount': loan[6],
            'down_payment': loan[7],
            'total_amount': loan[8],
            'loan_date': loan[9],
            'status': loan[10],
            'customer_name': loan[11],
            'car_brand': loan[12],
            'car_model': loan[13]
        })
    return jsonify({'error': 'Loan not found'}), 404

@app.route('/api/loans/<int:loan_id>/payments', methods=['GET'])
def get_loan_payments(loan_id):
    """Get all payments for a loan"""
    payments = db.get_loan_payments(loan_id)
    payments_list = []
    for payment in payments:
        payments_list.append({
            'payment_id': payment[0],
            'loan_id': payment[1],
            'payment_date': payment[2],
            'amount_paid': payment[3],
            'principal_paid': payment[4],
            'interest_paid': payment[5],
            'balance_remaining': payment[6],
            'payment_status': payment[7],
            'notes': payment[8]
        })
    return jsonify(payments_list)

@app.route('/api/loans/<int:loan_id>/payments', methods=['POST'])
def add_loan_payment(loan_id):
    """Record a new payment for a loan"""
    data = request.json
    
    success = db.add_loan_payment(
        loan_id,
        data['payment_date'],
        float(data['amount_paid']),
        float(data['principal_paid']),
        float(data['interest_paid']),
        float(data['balance_remaining']),
        data.get('payment_status', 'Paid'),
        data.get('notes', '')
    )
    
    if success:
        return jsonify({'success': True, 'message': 'Payment recorded successfully!'})
    return jsonify({'success': False, 'message': 'Failed to record payment'}), 500

# ============ REPORTS ROUTES ============

@app.route('/api/reports/sales', methods=['GET'])
def get_sales_report():
    """Get sales report"""
    report = db.get_sales_report()
    return jsonify({
        'total_sales': report[0],
        'total_revenue': report[1]
    })

@app.route('/api/reports/dashboard', methods=['GET'])
def get_dashboard_stats():
    """Get dashboard statistics"""
    cars = db.get_all_cars()
    customers = db.get_all_customers()
    sales_report = db.get_sales_report()
    
    return jsonify({
        'total_cars': len(cars),
        'total_customers': len(customers),
        'total_sales': sales_report[0],
        'total_revenue': sales_report[1],
        'booking_queue_size': booking_queue.size()
    })

@app.route('/api/reports/analytics', methods=['GET'])
def get_detailed_analytics():
    """Get comprehensive analytics for reports page"""
    try:
        # Create a fresh connection for this request
        import sqlite3
        conn = sqlite3.connect('car_showroom.db')
        cursor = conn.cursor()
        
        # Sales by Brand
        sales_by_brand = cursor.execute('''
            SELECT c.brand, COUNT(s.sale_id) as total_sales, SUM(s.sale_price) as revenue
            FROM sales s
            JOIN cars c ON s.car_id = c.car_id
            GROUP BY c.brand
            ORDER BY revenue DESC
        ''').fetchall()
        
        # Top Customers
        top_customers = cursor.execute('''
            SELECT cu.name, COUNT(s.sale_id) as purchases, SUM(s.sale_price) as total_spent
            FROM sales s
            JOIN customers cu ON s.customer_id = cu.customer_id
            GROUP BY cu.customer_id
            ORDER BY total_spent DESC
            LIMIT 5
        ''').fetchall()
        
        # Inventory Analysis
        inventory_stats = cursor.execute('''
            SELECT 
                SUM(quantity) as total_inventory,
                SUM(CASE WHEN status = 'Available' THEN quantity ELSE 0 END) as available,
                SUM(CASE WHEN status = 'Sold' THEN quantity ELSE 0 END) as sold,
                AVG(price) as avg_price,
                MIN(price) as min_price,
                MAX(price) as max_price
            FROM cars
        ''').fetchone()
        
        # Most Popular Car Models
        popular_models = cursor.execute('''
            SELECT c.brand, c.model, COUNT(s.sale_id) as sales_count
            FROM sales s
            JOIN cars c ON s.car_id = c.car_id
            GROUP BY c.car_id
            ORDER BY sales_count DESC
            LIMIT 5
        ''').fetchall()
        
        # Cars by Price Range
        price_ranges = cursor.execute('''
            SELECT 
                CASE 
                    WHEN price < 20000 THEN 'Budget (<$20k)'
                    WHEN price BETWEEN 20000 AND 40000 THEN 'Mid-Range ($20k-$40k)'
                    WHEN price BETWEEN 40000 AND 60000 THEN 'Premium ($40k-$60k)'
                    ELSE 'Luxury (>$60k)'
                END as price_range,
                COUNT(*) as count
            FROM cars
            GROUP BY price_range
        ''').fetchall()
        
        # Loan Statistics
        loan_stats = cursor.execute('''
            SELECT 
                COUNT(*) as total_loans,
                SUM(loan_amount) as total_loaned,
                AVG(loan_amount) as avg_loan,
                SUM(CASE WHEN status = 'Active' THEN 1 ELSE 0 END) as active_loans,
                SUM(CASE WHEN status = 'Completed' THEN 1 ELSE 0 END) as completed_loans,
                AVG(interest_rate) as avg_interest_rate
            FROM loans
        ''').fetchone()
        
        # Sales Trend (Last 6 months)
        sales_trend = cursor.execute('''
            SELECT 
                strftime('%Y-%m', sale_date) as month,
                COUNT(*) as sales,
                SUM(sale_price) as revenue
            FROM sales
            WHERE sale_date >= date('now', '-6 months')
            GROUP BY month
            ORDER BY month
        ''').fetchall()
        
        # Payment Mode Distribution
        payment_modes = cursor.execute('''
            SELECT payment_mode, COUNT(*) as count, SUM(sale_price) as total
            FROM sales
            GROUP BY payment_mode
        ''').fetchall()
        
        conn.close()
        
        return jsonify({
            'sales_by_brand': [{'brand': x[0], 'sales': x[1], 'revenue': x[2]} for x in sales_by_brand],
            'top_customers': [{'name': x[0], 'purchases': x[1], 'spent': x[2]} for x in top_customers],
            'inventory_stats': {
                'total': inventory_stats[0] or 0,
                'available': inventory_stats[1] or 0,
                'sold': inventory_stats[2] or 0,
                'avg_price': inventory_stats[3] or 0,
                'min_price': inventory_stats[4] or 0,
                'max_price': inventory_stats[5] or 0
            },
            'popular_models': [{'brand': x[0], 'model': x[1], 'count': x[2]} for x in popular_models],
            'price_ranges': [{'range': x[0], 'count': x[1]} for x in price_ranges],
            'loan_stats': {
                'total_loans': loan_stats[0] or 0,
                'total_loaned': loan_stats[1] or 0,
                'avg_loan': loan_stats[2] or 0,
                'active_loans': loan_stats[3] or 0,
                'completed_loans': loan_stats[4] or 0,
                'avg_interest': loan_stats[5] or 0
            } if loan_stats else {},
            'sales_trend': [{'month': x[0], 'sales': x[1], 'revenue': x[2]} for x in sales_trend],
            'payment_modes': [{'mode': x[0], 'count': x[1], 'total': x[2]} for x in payment_modes]
        })
    except Exception as e:
        print(f"Error in analytics endpoint: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("\n" + "="*60)
    print(" "*10 + "CAR SHOWROOM MANAGEMENT SYSTEM - WEB")
    print("="*60)
    print("\n🌐 Starting web server...")
    print("📱 Open your browser and go to: http://localhost:5000")
    print("\nPress Ctrl+C to stop the server\n")
    print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
