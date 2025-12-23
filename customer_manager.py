"""
Customer Management Module
Handles customer registration and management
"""

from database import Database

class CustomerManager:
    def __init__(self, db):
        """Initialize customer manager with database connection"""
        self.db = db
    
    def add_customer(self):
        """Register a new customer"""
        print("\n=== Add New Customer ===")
        try:
            name = input("Enter name: ").strip()
            phone = input("Enter phone: ").strip()
            email = input("Enter email: ").strip()
            address = input("Enter address: ").strip()
            
            if not name or not phone:
                print("Name and phone are required!")
                return None
            
            success, message = self.db.add_customer(name, phone, email, address)
            print(message)
            
            if success:
                # Return customer data for immediate use
                customer = self.db.search_customer_by_phone(phone)
                return customer
            return None
        except Exception as e:
            print(f"Error: {str(e)}")
            return None
    
    def view_all_customers(self):
        """Display all registered customers"""
        customers = self.db.get_all_customers()
        
        if not customers:
            print("\nNo customers registered!")
            return
        
        print("\n" + "="*90)
        print(f"{'ID':<5} {'Name':<20} {'Phone':<15} {'Email':<25} {'Address':<20}")
        print("="*90)
        
        for customer in customers:
            email = customer[3] if customer[3] else "N/A"
            address = customer[4] if customer[4] else "N/A"
            print(f"{customer[0]:<5} {customer[1]:<20} {customer[2]:<15} {email:<25} {address:<20}")
        print("="*90)
    
    def search_customer(self):
        """Search for a customer by phone number"""
        print("\n=== Search Customer ===")
        phone = input("Enter phone number: ").strip()
        
        customer = self.db.search_customer_by_phone(phone)
        
        if not customer:
            print("Customer not found!")
            return None
        
        print("\nCustomer Details:")
        print(f"ID: {customer[0]}")
        print(f"Name: {customer[1]}")
        print(f"Phone: {customer[2]}")
        print(f"Email: {customer[3] if customer[3] else 'N/A'}")
        print(f"Address: {customer[4] if customer[4] else 'N/A'}")
        
        return customer
    
    def get_customer_by_id(self, customer_id):
        """Get customer details by ID"""
        return self.db.get_customer_by_id(customer_id)
