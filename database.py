"""
Database Module - Handles all SQLite database operations
Demonstrates DBMS concepts: CRUD operations, relationships, queries
"""

import sqlite3
from datetime import datetime
import os

class Database:
    def __init__(self, db_name="car_showroom.db"):
        """Initialize SQLite database connection and create tables if not exist"""
        self.db_name = db_name
        self.conn = None
        self.cursor = None
        self.connect()
        self.create_tables()
    
    def connect(self):
        """Establish SQLite database connection"""
        try:
            self.conn = sqlite3.connect(self.db_name, check_same_thread=False)
            self.cursor = self.conn.cursor()
            print("✓ Connected to SQLite Database")
        except Exception as e:
            print(f"Error connecting to database: {e}")
            raise
    
    def create_tables(self):
        """Create tables with relationships (One-to-Many: Cars to Sales)"""
        try:
            # Cars Table
            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS cars (
                    car_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    brand TEXT NOT NULL,
                    model TEXT NOT NULL,
                    year INTEGER NOT NULL,
                    price REAL NOT NULL,
                    color TEXT,
                    quantity INTEGER DEFAULT 1,
                    status TEXT DEFAULT 'Available',
                    image_url TEXT
                )
            ''')
            
            # Customers Table
            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS customers (
                    customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    phone TEXT NOT NULL UNIQUE,
                    email TEXT,
                    address TEXT
                )
            ''')
            
            # Sales Table (Relationship: Foreign Keys)
            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS sales (
                    sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    car_id INTEGER NOT NULL,
                    customer_id INTEGER NOT NULL,
                    sale_date TEXT NOT NULL,
                    sale_price REAL NOT NULL,
                    payment_mode TEXT,
                    FOREIGN KEY (car_id) REFERENCES cars(car_id),
                    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
                )
            ''')
            
            # Loans Table (Relationship: Foreign Keys)
            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS loans (
                    loan_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    customer_id INTEGER NOT NULL,
                    car_id INTEGER NOT NULL,
                    loan_amount REAL NOT NULL,
                    interest_rate REAL NOT NULL,
                    tenure_months INTEGER NOT NULL,
                    emi_amount REAL NOT NULL,
                    down_payment REAL NOT NULL,
                    total_amount REAL NOT NULL,
                    loan_date TEXT NOT NULL,
                    status TEXT DEFAULT 'Active',
                    FOREIGN KEY (car_id) REFERENCES cars(car_id),
                    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
                )
            ''')
            
            # Loan Payments Table (Track individual payments)
            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS loan_payments (
                    payment_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    loan_id INTEGER NOT NULL,
                    payment_date TEXT NOT NULL,
                    amount_paid REAL NOT NULL,
                    principal_paid REAL NOT NULL,
                    interest_paid REAL NOT NULL,
                    balance_remaining REAL NOT NULL,
                    payment_status TEXT DEFAULT 'Paid',
                    notes TEXT,
                    FOREIGN KEY (loan_id) REFERENCES loans(loan_id)
                )
            ''')
            
            self.conn.commit()
            print("✓ Tables created successfully")
        except Exception as e:
            print(f"Error creating tables: {e}")
    
    #  CAR OPERATIONS 
    
    def add_car(self, brand, model, year, price, color, quantity=1, image_url=None):
        """Insert a new car into database (CREATE operation)"""
        try:
            sql = '''
                INSERT INTO cars (brand, model, year, price, color, quantity, status, image_url)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            '''
            self.cursor.execute(sql, (brand, model, year, price, color, quantity, 'Available', image_url))
            self.conn.commit()
            return True, "Car added successfully!"
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def get_all_cars(self):
        """Retrieve all cars from database (READ operation)"""
        try:
            self.cursor.execute('SELECT * FROM cars')
            return self.cursor.fetchall()
        except Exception as e:
            print(f"Error fetching cars: {e}")
            return []
    
    def get_car_by_id(self, car_id):
        """Retrieve specific car by ID (READ operation)"""
        try:
            self.cursor.execute('SELECT * FROM cars WHERE car_id = ?', (car_id,))
            return self.cursor.fetchone()
        except Exception as e:
            print(f"Error fetching car: {e}")
            return None
    
    def update_car(self, car_id, brand, model, year, price, color, quantity, image_url=None):
        """Update car details (UPDATE operation)"""
        try:
            sql = '''
                UPDATE cars 
                SET brand=?, model=?, year=?, price=?, color=?, quantity=?, image_url=?
                WHERE car_id=?
            '''
            self.cursor.execute(sql, (brand, model, year, price, color, quantity, image_url, car_id))
            self.conn.commit()
            return True, "Car updated successfully!"
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def delete_car(self, car_id):
        """Delete a car from database (DELETE operation)"""
        try:
            self.cursor.execute('DELETE FROM cars WHERE car_id=?', (car_id,))
            self.conn.commit()
            return True, "Car deleted successfully!"
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def search_cars(self, keyword):
        """Search cars by brand or model (READ with WHERE clause)"""
        try:
            sql = '''
                SELECT * FROM cars 
                WHERE brand LIKE ? OR model LIKE ?
            '''
            self.cursor.execute(sql, (f'%{keyword}%', f'%{keyword}%'))
            return self.cursor.fetchall()
        except Exception as e:
            print(f"Error searching cars: {e}")
            return []
    
    # ============ CUSTOMER OPERATIONS ============
    
    def add_customer(self, name, phone, email, address):
        """Insert a new customer (CREATE operation)"""
        try:
            self.cursor.execute('''
                INSERT INTO customers (name, phone, email, address)
                VALUES (?, ?, ?, ?)
            ''', (name, phone, email, address))
            self.conn.commit()
            return True, "Customer added successfully!"
        except sqlite3.IntegrityError:
            return False, "Phone number already exists!"
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def get_all_customers(self):
        """Retrieve all customers (READ operation)"""
        try:
            self.cursor.execute('SELECT * FROM customers')
            return self.cursor.fetchall()
        except Exception as e:
            print(f"Error fetching customers: {e}")
            return []
    
    def get_customer_by_id(self, customer_id):
        """Retrieve specific customer by ID (READ operation)"""
        try:
            self.cursor.execute('SELECT * FROM customers WHERE customer_id = ?', (customer_id,))
            return self.cursor.fetchone()
        except Exception as e:
            print(f"Error fetching customer: {e}")
            return None
    
    def search_customer_by_phone(self, phone):
        """Search customer by phone number (READ with WHERE clause)"""
        try:
            self.cursor.execute('SELECT * FROM customers WHERE phone = ?', (phone,))
            return self.cursor.fetchone()
        except Exception as e:
            print(f"Error searching customer: {e}")
            return None
    
    # ============ SALES OPERATIONS ============
    
    def record_sale(self, car_id, customer_id, sale_price, payment_mode):
        """Record a new sale (demonstrates JOIN and transaction - CREATE operation)"""
        try:
            # Check if car is available
            car = self.get_car_by_id(car_id)
            if not car or car[7] == 'Sold' or car[6] <= 0:
                return False, "Car not available!"
            
            # Record sale
            sale_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self.cursor.execute('''
                INSERT INTO sales (car_id, customer_id, sale_date, sale_price, payment_mode)
                VALUES (?, ?, ?, ?, ?)
            ''', (car_id, customer_id, sale_date, sale_price, payment_mode))
            
            # Update car quantity and status (demonstrates transaction)
            new_quantity = car[6] - 1
            new_status = 'Sold' if new_quantity == 0 else 'Available'
            self.cursor.execute('''
                UPDATE cars 
                SET quantity=?, status=?
                WHERE car_id=?
            ''', (new_quantity, new_status, car_id))
            
            self.conn.commit()
            return True, "Sale recorded successfully!"
        except Exception as e:
            self.conn.rollback()
            return False, f"Error: {str(e)}"
    
    def get_all_sales(self):
        """Retrieve all sales with JOIN (DBMS concept - READ with JOIN)"""
        try:
            self.cursor.execute('''
                SELECT s.sale_id, c.brand, c.model, cu.name, s.sale_date, s.sale_price, s.payment_mode
                FROM sales s
                JOIN cars c ON s.car_id = c.car_id
                JOIN customers cu ON s.customer_id = cu.customer_id
                ORDER BY s.sale_date DESC
            ''')
            return self.cursor.fetchall()
        except Exception as e:
            print(f"Error fetching sales: {e}")
            return []
    
    def get_sales_report(self):
        """Generate sales report with aggregation (GROUP BY, COUNT, SUM)"""
        try:
            self.cursor.execute('''
                SELECT COUNT(*) as total_sales, SUM(sale_price) as total_revenue
                FROM sales
            ''')
            return self.cursor.fetchone()
        except Exception as e:
            print(f"Error generating report: {e}")
            return (0, 0)
    
    # ============ LOAN OPERATIONS ============
    
    def add_loan(self, customer_id, car_id, loan_amount, interest_rate, tenure_months, 
                 emi_amount, down_payment, total_amount, loan_date):
        """Record a new loan (CREATE operation)"""
        try:
            self.cursor.execute('''
                INSERT INTO loans (customer_id, car_id, loan_amount, interest_rate, 
                                  tenure_months, emi_amount, down_payment, total_amount, loan_date, status)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'Active')
            ''', (customer_id, car_id, loan_amount, interest_rate, tenure_months, 
                  emi_amount, down_payment, total_amount, loan_date))
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Error adding loan: {e}")
            return False
    
    def get_all_loans(self):
        """Retrieve all loans with JOIN (READ with JOIN)"""
        try:
            self.cursor.execute('''
                SELECT l.loan_id, cu.name, c.brand, c.model, l.loan_amount, 
                       l.tenure_months, l.emi_amount, l.interest_rate, l.loan_date, l.status
                FROM loans l
                JOIN cars c ON l.car_id = c.car_id
                JOIN customers cu ON l.customer_id = cu.customer_id
                ORDER BY l.loan_date DESC
            ''')
            return self.cursor.fetchall()
        except Exception as e:
            print(f"Error fetching loans: {e}")
            return []
    
    def get_loans_by_customer(self, customer_id):
        """Get all loans for a specific customer"""
        try:
            self.cursor.execute('''
                SELECT l.loan_id, c.brand, c.model, l.loan_amount, 
                       l.tenure_months, l.emi_amount, l.interest_rate, l.loan_date, l.status
                FROM loans l
                JOIN cars c ON l.car_id = c.car_id
                WHERE l.customer_id = ?
                ORDER BY l.loan_date DESC
            ''', (customer_id,))
            return self.cursor.fetchall()
        except Exception as e:
            print(f"Error fetching customer loans: {e}")
            return []
    
    def add_loan_payment(self, loan_id, payment_date, amount_paid, principal_paid, 
                        interest_paid, balance_remaining, payment_status='Paid', notes=''):
        """Record a loan payment"""
        try:
            self.cursor.execute('''
                INSERT INTO loan_payments (loan_id, payment_date, amount_paid, principal_paid,
                                          interest_paid, balance_remaining, payment_status, notes)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (loan_id, payment_date, amount_paid, principal_paid, interest_paid, 
                  balance_remaining, payment_status, notes))
            self.conn.commit()
            
            # Update loan status if fully paid
            if balance_remaining <= 0:
                self.cursor.execute('''
                    UPDATE loans SET status = 'Completed' WHERE loan_id = ?
                ''', (loan_id,))
                self.conn.commit()
            
            return True
        except Exception as e:
            print(f"Error adding loan payment: {e}")
            return False
    
    def get_loan_payments(self, loan_id):
        """Get all payments for a specific loan"""
        try:
            self.cursor.execute('''
                SELECT * FROM loan_payments 
                WHERE loan_id = ?
                ORDER BY payment_date ASC
            ''', (loan_id,))
            return self.cursor.fetchall()
        except Exception as e:
            print(f"Error fetching loan payments: {e}")
            return []
    
    def get_loan_by_id(self, loan_id):
        """Get specific loan details"""
        try:
            self.cursor.execute('''
                SELECT l.*, c.name as customer_name, cr.brand, cr.model
                FROM loans l
                JOIN customers c ON l.customer_id = c.customer_id
                JOIN cars cr ON l.car_id = cr.car_id
                WHERE l.loan_id = ?
            ''', (loan_id,))
            return self.cursor.fetchone()
        except Exception as e:
            print(f"Error fetching loan: {e}")
            return None
    
    def close(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()
            print("✓ Database connection closed")
