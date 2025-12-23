"""
Sample Data Generator
Run this file to populate the database with sample data for testing
"""

from database import Database

def populate_sample_data():
    """Add sample cars, customers, and sales to database"""
    db = Database()
    
    print("Populating database with sample data...\n")
    
    # Sample Cars
    cars = [
        ("Toyota", "Camry", 2023, 28000.00, "Silver", 5),
        ("Honda", "Civic", 2023, 25000.00, "Black", 3),
        ("Ford", "Mustang", 2022, 45000.00, "Red", 2),
        ("Tesla", "Model 3", 2023, 52000.00, "White", 4),
        ("BMW", "X5", 2023, 65000.00, "Blue", 2),
        ("Mercedes", "C-Class", 2022, 55000.00, "Gray", 3),
        ("Audi", "A4", 2023, 48000.00, "Black", 4),
        ("Hyundai", "Elantra", 2023, 22000.00, "White", 6),
        ("Nissan", "Altima", 2022, 26000.00, "Blue", 5),
        ("Chevrolet", "Malibu", 2023, 27000.00, "Red", 3),
    ]
    
    print("Adding cars to inventory...")
    for car in cars:
        success, message = db.add_car(*car)
        if success:
            print(f"✓ Added: {car[0]} {car[1]} ({car[2]})")
    
    # Sample Customers
    customers = [
        ("Rajesh Kumar", "9876543210", "rajesh@email.com", "123 Main St, Chennai"),
        ("Priya Sharma", "9876543211", "priya@email.com", "456 Park Ave, Mumbai"),
        ("Amit Patel", "9876543212", "amit@email.com", "789 Lake Rd, Delhi"),
        ("Sneha Reddy", "9876543213", "sneha@email.com", "321 Hill St, Bangalore"),
        ("Vikram Singh", "9876543214", "vikram@email.com", "654 Ocean Dr, Pune"),
    ]
    
    print("\nAdding customers...")
    for customer in customers:
        success, message = db.add_customer(*customer)
        if success:
            print(f"✓ Registered: {customer[0]}")
    
    # Sample Sales
    print("\nRecording sample sales...")
    sales = [
        (1, 1, 28000.00, "Cash"),      # Toyota Camry to Rajesh
        (2, 2, 25000.00, "Card"),      # Honda Civic to Priya
        (3, 3, 45000.00, "Loan"),      # Ford Mustang to Amit
    ]
    
    for sale in sales:
        success, message = db.record_sale(*sale)
        if success:
            print(f"✓ {message}")
    
    print("\n" + "="*60)
    print("Sample data loaded successfully!")
    print("="*60)
    print("\nYou can now run main.py to explore the system with sample data.")
    
    db.close()

if __name__ == "__main__":
    populate_sample_data()
