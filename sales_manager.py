"""
Sales and Booking Management Module
Demonstrates Queue (for booking queue) and Stack (for viewing recent sales)
"""

from database import Database
from data_structures import Queue, Stack
from datetime import datetime

class SalesManager:
    def __init__(self, db):
        """Initialize sales manager with database and data structures"""
        self.db = db
        self.booking_queue = Queue()  # Queue for customer bookings
        self.recent_sales_stack = Stack()  # Stack for recent sales history
    
    def add_to_booking_queue(self, customer_name, customer_phone, car_preference):
        """Add customer to booking queue (FIFO)"""
        booking = {
            'customer_name': customer_name,
            'customer_phone': customer_phone,
            'car_preference': car_preference,
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.booking_queue.enqueue(booking)
        print(f"\n{customer_name} added to booking queue!")
        print(f"Position in queue: {self.booking_queue.size()}")
    
    def view_booking_queue(self):
        """Display all bookings in queue"""
        if self.booking_queue.is_empty():
            print("\nBooking queue is empty!")
            return
        
        print("\n=== Booking Queue (FIFO) ===")
        print(f"Total bookings: {self.booking_queue.size()}\n")
        
        bookings = self.booking_queue.display()
        print("="*80)
        print(f"{'Pos':<5} {'Customer':<20} {'Phone':<15} {'Preference':<20} {'Time':<20}")
        print("="*80)
        
        for i, booking in enumerate(bookings, 1):
            print(f"{i:<5} {booking['customer_name']:<20} {booking['customer_phone']:<15} "
                  f"{booking['car_preference']:<20} {booking['timestamp']:<20}")
        print("="*80)
    
    def process_next_booking(self):
        """Process next customer from booking queue"""
        if self.booking_queue.is_empty():
            print("\nNo bookings in queue!")
            return
        
        booking = self.booking_queue.dequeue()
        print(f"\nProcessing booking for: {booking['customer_name']}")
        print(f"Phone: {booking['customer_phone']}")
        print(f"Preference: {booking['car_preference']}")
        print(f"Remaining in queue: {self.booking_queue.size()}")
        
        return booking
    
    def record_sale(self):
        """Record a new car sale"""
        print("\n=== Record Sale ===")
        try:
            # Check if there's a booking to process
            if not self.booking_queue.is_empty():
                process = input("Process next booking from queue? (yes/no): ").lower()
                if process == 'yes':
                    booking = self.process_next_booking()
                    if booking:
                        print(f"\nProcessing sale for {booking['customer_name']}")
            
            # Get or create customer
            phone = input("\nEnter customer phone: ").strip()
            customer = self.db.search_customer_by_phone(phone)
            
            if not customer:
                print("Customer not found. Please register first.")
                name = input("Enter customer name: ").strip()
                email = input("Enter email (optional): ").strip()
                address = input("Enter address (optional): ").strip()
                
                success, message = self.db.add_customer(name, phone, email, address)
                if not success:
                    print(message)
                    return
                customer = self.db.search_customer_by_phone(phone)
            
            customer_id = customer[0]
            print(f"Customer: {customer[1]}")
            
            # Select car
            car_id = int(input("Enter car ID: "))
            car = self.db.get_car_by_id(car_id)
            
            if not car:
                print("Car not found!")
                return
            
            if car[7] == 'Sold' or car[6] <= 0:
                print("Car not available!")
                return
            
            print(f"\nCar: {car[1]} {car[2]} ({car[3]})")
            print(f"Price: ${car[4]:.2f}")
            
            # Get sale details
            sale_price = float(input("Enter sale price: "))
            payment_mode = input("Enter payment mode (Cash/Card/Loan): ").strip()
            
            # Record the sale
            success, message = self.db.record_sale(car_id, customer_id, sale_price, payment_mode)
            
            if success:
                print(message)
                # Add to recent sales stack
                sale_record = {
                    'car': f"{car[1]} {car[2]}",
                    'customer': customer[1],
                    'price': sale_price,
                    'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                self.recent_sales_stack.push(sale_record)
            else:
                print(message)
        
        except ValueError:
            print("Invalid input!")
        except Exception as e:
            print(f"Error: {str(e)}")
    
    def view_all_sales(self):
        """Display all sales records with JOIN"""
        sales = self.db.get_all_sales()
        
        if not sales:
            print("\nNo sales recorded!")
            return
        
        print("\n=== All Sales Records ===")
        print("="*110)
        print(f"{'Sale ID':<8} {'Brand':<15} {'Model':<15} {'Customer':<20} {'Date':<20} {'Price':<12} {'Payment':<10}")
        print("="*110)
        
        for sale in sales:
            print(f"{sale[0]:<8} {sale[1]:<15} {sale[2]:<15} {sale[3]:<20} "
                  f"{sale[4]:<20} ${sale[5]:<11.2f} {sale[6]:<10}")
        print("="*110)
    
    def view_recent_sales(self):
        """View recent sales from stack (LIFO)"""
        if self.recent_sales_stack.is_empty():
            print("\nNo recent sales in this session!")
            return
        
        print("\n=== Recent Sales (Stack - LIFO) ===")
        print(f"Total recent sales: {self.recent_sales_stack.size()}\n")
        
        sales = self.recent_sales_stack.display()
        print("="*90)
        print(f"{'#':<3} {'Car':<25} {'Customer':<20} {'Price':<12} {'Date':<20}")
        print("="*90)
        
        for i, sale in enumerate(reversed(sales), 1):
            print(f"{i:<3} {sale['car']:<25} {sale['customer']:<20} "
                  f"${sale['price']:<11.2f} {sale['date']:<20}")
        print("="*90)
    
    def undo_last_sale_view(self):
        """Demonstrate stack pop operation"""
        if self.recent_sales_stack.is_empty():
            print("\nNo sales to remove from stack!")
            return
        
        sale = self.recent_sales_stack.pop()
        print(f"\nRemoved from recent sales: {sale['car']} - {sale['customer']}")
        print(f"Remaining in stack: {self.recent_sales_stack.size()}")
    
    def generate_sales_report(self):
        """Generate sales summary report"""
        print("\n=== Sales Report ===")
        
        result = self.db.get_sales_report()
        total_sales = result[0] if result[0] else 0
        total_revenue = result[1] if result[1] else 0.0
        
        print(f"Total Sales: {total_sales}")
        print(f"Total Revenue: ${total_revenue:.2f}")
        
        if total_sales > 0:
            avg_sale = total_revenue / total_sales
            print(f"Average Sale Price: ${avg_sale:.2f}")
