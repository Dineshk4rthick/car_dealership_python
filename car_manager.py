"""
Car Management Module
Handles all car-related operations with data structure integration
"""

from database import Database
from data_structures import BinarySearchTree, bubble_sort

class CarManager:
    def __init__(self, db):
        """Initialize car manager with database connection"""
        self.db = db
    
    def add_car(self):
        """Add a new car to inventory"""
        print("\n=== Add New Car ===")
        try:
            brand = input("Enter brand: ").strip()
            model = input("Enter model: ").strip()
            year = int(input("Enter year: "))
            price = float(input("Enter price: "))
            color = input("Enter color: ").strip()
            quantity = int(input("Enter quantity: "))
            
            if year < 1900 or year > 2030:
                print("Invalid year!")
                return
            
            if price <= 0 or quantity <= 0:
                print("Price and quantity must be positive!")
                return
            
            success, message = self.db.add_car(brand, model, year, price, color, quantity)
            print(message)
        except ValueError:
            print("Invalid input! Please enter correct data types.")
    
    def view_all_cars(self):
        """Display all cars in inventory"""
        cars = self.db.get_all_cars()
        
        if not cars:
            print("\nNo cars in inventory!")
            return
        
        print("\n" + "="*100)
        print(f"{'ID':<5} {'Brand':<15} {'Model':<15} {'Year':<6} {'Price':<12} {'Color':<10} {'Qty':<5} {'Status':<10}")
        print("="*100)
        
        for car in cars:
            print(f"{car[0]:<5} {car[1]:<15} {car[2]:<15} {car[3]:<6} ${car[4]:<11.2f} {car[5]:<10} {car[6]:<5} {car[7]:<10}")
        print("="*100)
    
    def update_car(self):
        """Update existing car details"""
        print("\n=== Update Car ===")
        try:
            car_id = int(input("Enter car ID to update: "))
            car = self.db.get_car_by_id(car_id)
            
            if not car:
                print("Car not found!")
                return
            
            print(f"\nCurrent details: {car[1]} {car[2]}, Year: {car[3]}, Price: ${car[4]}")
            print("Enter new details (press Enter to keep current value):")
            
            brand = input(f"Brand [{car[1]}]: ").strip() or car[1]
            model = input(f"Model [{car[2]}]: ").strip() or car[2]
            year_input = input(f"Year [{car[3]}]: ").strip()
            year = int(year_input) if year_input else car[3]
            price_input = input(f"Price [{car[4]}]: ").strip()
            price = float(price_input) if price_input else car[4]
            color = input(f"Color [{car[5]}]: ").strip() or car[5]
            qty_input = input(f"Quantity [{car[6]}]: ").strip()
            quantity = int(qty_input) if qty_input else car[6]
            
            success, message = self.db.update_car(car_id, brand, model, year, price, color, quantity)
            print(message)
        except ValueError:
            print("Invalid input!")
        except Exception as e:
            print(f"Error: {str(e)}")
    
    def delete_car(self):
        """Delete a car from inventory"""
        print("\n=== Delete Car ===")
        try:
            car_id = int(input("Enter car ID to delete: "))
            car = self.db.get_car_by_id(car_id)
            
            if not car:
                print("Car not found!")
                return
            
            confirm = input(f"Delete {car[1]} {car[2]}? (yes/no): ").lower()
            if confirm == 'yes':
                success, message = self.db.delete_car(car_id)
                print(message)
            else:
                print("Deletion cancelled.")
        except ValueError:
            print("Invalid car ID!")
    
    def search_cars(self):
        """Search cars by brand or model"""
        print("\n=== Search Cars ===")
        keyword = input("Enter brand or model to search: ").strip()
        
        cars = self.db.search_cars(keyword)
        
        if not cars:
            print(f"No cars found matching '{keyword}'")
            return
        
        print(f"\nFound {len(cars)} car(s):")
        print("="*100)
        print(f"{'ID':<5} {'Brand':<15} {'Model':<15} {'Year':<6} {'Price':<12} {'Color':<10} {'Qty':<5} {'Status':<10}")
        print("="*100)
        
        for car in cars:
            print(f"{car[0]:<5} {car[1]:<15} {car[2]:<15} {car[3]:<6} ${car[4]:<11.2f} {car[5]:<10} {car[6]:<5} {car[7]:<10}")
        print("="*100)
    
    def search_by_price_range(self):
        """Search cars by price range using BST"""
        print("\n=== Search by Price Range (BST Implementation) ===")
        try:
            min_price = float(input("Enter minimum price: "))
            max_price = float(input("Enter maximum price: "))
            
            if min_price > max_price:
                print("Minimum price cannot be greater than maximum price!")
                return
            
            # Build BST from all cars
            bst = BinarySearchTree()
            all_cars = self.db.get_all_cars()
            
            for car in all_cars:
                bst.insert(car[4], car)  # Insert with price as key
            
            # Search in range
            results = bst.search_range(min_price, max_price)
            
            if not results:
                print(f"No cars found in price range ${min_price} - ${max_price}")
                return
            
            print(f"\nFound {len(results)} car(s) in price range:")
            print("="*100)
            print(f"{'ID':<5} {'Brand':<15} {'Model':<15} {'Year':<6} {'Price':<12} {'Color':<10} {'Qty':<5} {'Status':<10}")
            print("="*100)
            
            for price, car in results:
                print(f"{car[0]:<5} {car[1]:<15} {car[2]:<15} {car[3]:<6} ${car[4]:<11.2f} {car[5]:<10} {car[6]:<5} {car[7]:<10}")
            print("="*100)
        except ValueError:
            print("Invalid price input!")
    
    def sort_cars(self):
        """Sort cars by different attributes using bubble sort"""
        print("\n=== Sort Cars ===")
        print("1. Sort by Price (Low to High)")
        print("2. Sort by Price (High to Low)")
        print("3. Sort by Year (Newest First)")
        print("4. Sort by Brand (A-Z)")
        
        choice = input("Enter choice: ").strip()
        
        cars = list(self.db.get_all_cars())
        
        if not cars:
            print("No cars to sort!")
            return
        
        if choice == '1':
            sorted_cars = bubble_sort(cars, lambda x: x[4])  # Sort by price
        elif choice == '2':
            sorted_cars = bubble_sort(cars, lambda x: -x[4])  # Sort by price (descending)
        elif choice == '3':
            sorted_cars = bubble_sort(cars, lambda x: -x[3])  # Sort by year (descending)
        elif choice == '4':
            sorted_cars = bubble_sort(cars, lambda x: x[1].lower())  # Sort by brand
        else:
            print("Invalid choice!")
            return
        
        print("\n" + "="*100)
        print(f"{'ID':<5} {'Brand':<15} {'Model':<15} {'Year':<6} {'Price':<12} {'Color':<10} {'Qty':<5} {'Status':<10}")
        print("="*100)
        
        for car in sorted_cars:
            print(f"{car[0]:<5} {car[1]:<15} {car[2]:<15} {car[3]:<6} ${car[4]:<11.2f} {car[5]:<10} {car[6]:<5} {car[7]:<10}")
        print("="*100)
