"""
Car Showroom Management System - Main Application
Menu-driven interface for the complete system
"""

import os
import sys
from database import Database
from car_manager import CarManager
from customer_manager import CustomerManager
from sales_manager import SalesManager
from loan_manager import LoanManager

class ShowroomSystem:
    def __init__(self):
        """Initialize the showroom system"""
        self.db = Database()
        self.car_manager = CarManager(self.db)
        self.customer_manager = CustomerManager(self.db)
        self.sales_manager = SalesManager(self.db)
        self.loan_manager = LoanManager(self.db)
    
    def clear_screen(self):
        """Clear console screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def display_main_menu(self):
        """Display main menu"""
        print("\n" + "="*60)
        print(" "*15 + "CAR SHOWROOM MANAGEMENT SYSTEM")
        print("="*60)
        print("1.  Car Management")
        print("2.  Customer Management")
        print("3.  Sales & Booking")
        print("4.  Loan Calculator")
        print("5.  Reports")
        print("6.  Exit")
        print("="*60)
    
    def display_car_menu(self):
        """Display car management menu"""
        print("\n" + "="*60)
        print(" "*18 + "CAR MANAGEMENT MENU")
        print("="*60)
        print("1.  Add New Car")
        print("2.  View All Cars")
        print("3.  Update Car")
        print("4.  Delete Car")
        print("5.  Search Cars (by Brand/Model)")
        print("6.  Search by Price Range (BST)")
        print("7.  Sort Cars")
        print("8.  Back to Main Menu")
        print("="*60)
    
    def display_customer_menu(self):
        """Display customer management menu"""
        print("\n" + "="*60)
        print(" "*15 + "CUSTOMER MANAGEMENT MENU")
        print("="*60)
        print("1.  Add New Customer")
        print("2.  View All Customers")
        print("3.  Search Customer")
        print("4.  Back to Main Menu")
        print("="*60)
    
    def display_sales_menu(self):
        """Display sales and booking menu"""
        print("\n" + "="*60)
        print(" "*15 + "SALES & BOOKING MENU")
        print("="*60)
        print("1.  Add to Booking Queue")
        print("2.  View Booking Queue")
        print("3.  Process Next Booking")
        print("4.  Record Sale")
        print("5.  View All Sales")
        print("6.  View Recent Sales (Stack)")
        print("7.  Remove Last from Recent Sales (Stack Pop)")
        print("8.  Back to Main Menu")
        print("="*60)
    
    def display_reports_menu(self):
        """Display reports menu"""
        print("\n" + "="*60)
        print(" "*20 + "REPORTS MENU")
        print("="*60)
        print("1.  Sales Report")
        print("2.  Inventory Summary")
        print("3.  Customer List")
        print("4.  Back to Main Menu")
        print("="*60)
    
    def car_management(self):
        """Handle car management operations"""
        while True:
            self.display_car_menu()
            choice = input("\nEnter your choice: ").strip()
            
            if choice == '1':
                self.car_manager.add_car()
            elif choice == '2':
                self.car_manager.view_all_cars()
            elif choice == '3':
                self.car_manager.update_car()
            elif choice == '4':
                self.car_manager.delete_car()
            elif choice == '5':
                self.car_manager.search_cars()
            elif choice == '6':
                self.car_manager.search_by_price_range()
            elif choice == '7':
                self.car_manager.sort_cars()
            elif choice == '8':
                break
            else:
                print("Invalid choice! Please try again.")
            
            input("\nPress Enter to continue...")
    
    def customer_management(self):
        """Handle customer management operations"""
        while True:
            self.display_customer_menu()
            choice = input("\nEnter your choice: ").strip()
            
            if choice == '1':
                self.customer_manager.add_customer()
            elif choice == '2':
                self.customer_manager.view_all_customers()
            elif choice == '3':
                self.customer_manager.search_customer()
            elif choice == '4':
                break
            else:
                print("Invalid choice! Please try again.")
            
            input("\nPress Enter to continue...")
    
    def sales_and_booking(self):
        """Handle sales and booking operations"""
        while True:
            self.display_sales_menu()
            choice = input("\nEnter your choice: ").strip()
            
            if choice == '1':
                print("\n=== Add to Booking Queue ===")
                name = input("Enter customer name: ").strip()
                phone = input("Enter customer phone: ").strip()
                preference = input("Enter car preference: ").strip()
                self.sales_manager.add_to_booking_queue(name, phone, preference)
            elif choice == '2':
                self.sales_manager.view_booking_queue()
            elif choice == '3':
                self.sales_manager.process_next_booking()
            elif choice == '4':
                self.sales_manager.record_sale()
            elif choice == '5':
                self.sales_manager.view_all_sales()
            elif choice == '6':
                self.sales_manager.view_recent_sales()
            elif choice == '7':
                self.sales_manager.undo_last_sale_view()
            elif choice == '8':
                break
            else:
                print("Invalid choice! Please try again.")
            
            input("\nPress Enter to continue...")
    
    def display_loan_menu(self):
        """Display loan calculator menu"""
        print("\n" + "="*60)
        print(" "*17 + "LOAN CALCULATOR MENU")
        print("="*60)
        print("1.  Calculate EMI")
        print("2.  Record Loan")
        print("3.  View All Loans")
        print("4.  View Loan Summary")
        print("5.  Back to Main Menu")
        print("="*60)
    
    def loan_calculator(self):
        """Handle loan calculator operations"""
        while True:
            self.display_loan_menu()
            choice = input("\nEnter your choice: ").strip()
            
            if choice == '1':
                print("\n=== EMI Calculator ===")
                try:
                    car_price = float(input("Enter car price: $"))
                    down_payment = float(input("Enter down payment: $"))
                    rate = float(input("Enter annual interest rate (%): "))
                    tenure = int(input("Enter loan tenure (months): "))
                    
                    loan_details, message = self.loan_manager.calculate_loan_for_car(
                        car_price, down_payment, rate, tenure
                    )
                    
                    if loan_details:
                        print("\n" + "="*60)
                        print(" "*20 + "LOAN DETAILS")
                        print("="*60)
                        print(f"Car Price:                ${loan_details['car_price']:,.2f}")
                        print(f"Down Payment:             ${loan_details['down_payment']:,.2f}")
                        print("="*60)
                        print(f"Loan Amount (Principal):  ${loan_details['principal']:,.2f}")
                        print(f"Interest Rate:            {loan_details['rate']}% per annum")
                        print(f"Loan Tenure:              {loan_details['tenure']} months")
                        print("="*60)
                        print(f"Monthly EMI:              ${loan_details['emi']:,.2f}")
                        print("="*60)
                        print(f"Total Interest:           ${loan_details['total_interest']:,.2f}")
                        print(f"Total Amount Payable:     ${loan_details['total_amount']:,.2f}")
                        print("="*60)
                    else:
                        print(f"\nError: {message}")
                except ValueError:
                    print("\nError: Please enter valid numbers!")
                    
            elif choice == '2':
                print("\n=== Record Loan ===")
                try:
                    phone = input("Enter customer phone: ").strip()
                    customer = self.db.search_customer_by_phone(phone)
                    
                    if not customer:
                        print("Customer not found! Please register first.")
                        continue
                    
                    customer_id = customer[0]
                    print(f"Customer: {customer[1]}")
                    
                    car_id = int(input("Enter car ID: "))
                    loan_amount = float(input("Enter loan amount: $"))
                    rate = float(input("Enter annual interest rate (%): "))
                    tenure = int(input("Enter loan tenure (months): "))
                    down_payment = float(input("Enter down payment: $"))
                    
                    # Calculate EMI
                    emi_details = self.loan_manager.calculate_emi(loan_amount, rate, tenure)
                    if not emi_details:
                        print("\nError: Invalid loan parameters!")
                        continue
                    
                    # Record loan
                    success, message = self.loan_manager.record_loan(
                        customer_id, car_id, loan_amount, rate, tenure,
                        emi_details['emi'], down_payment
                    )
                    
                    if success:
                        print(f"\n{message}")
                        print(f"Monthly EMI: ${emi_details['emi']:,.2f}")
                        print(f"Total Payable: ${emi_details['total_amount']:,.2f}")
                    else:
                        print(f"\nError: {message}")
                        
                except ValueError:
                    print("\nError: Please enter valid values!")
                except Exception as e:
                    print(f"\nError: {str(e)}")
                    
            elif choice == '3':
                loans = self.loan_manager.get_all_loans()
                if not loans:
                    print("\nNo loans recorded!")
                else:
                    print("\n" + "="*120)
                    print(" "*50 + "ALL LOANS")
                    print("="*120)
                    print(f"{'ID':<5} {'Customer':<20} {'Car':<25} {'Amount':<12} {'Tenure':<10} {'EMI':<12} {'Rate':<8} {'Date':<20} {'Status':<10}")
                    print("="*120)
                    
                    for loan in loans:
                        print(f"{loan[0]:<5} {loan[1]:<20} {loan[2]} {loan[3]:<10} ${loan[4]:<11.2f} "
                              f"{loan[5]:<10} ${loan[6]:<11.2f} {loan[7]:<8}% {loan[8]:<20} {loan[9]:<10}")
                    print("="*120)
                    
            elif choice == '4':
                summary = self.loan_manager.get_loan_summary()
                print("\n" + "="*60)
                print(" "*20 + "LOAN SUMMARY")
                print("="*60)
                print(f"Total Loans:              {summary['total_loans']}")
                print(f"Total Loan Amount:        ${summary['total_loan_amount']:,.2f}")
                print(f"Total Interest:           ${summary['total_interest']:,.2f}")
                print(f"Average Tenure:           {summary['average_tenure']} months")
                print("="*60)
                
            elif choice == '5':
                break
            else:
                print("Invalid choice! Please try again.")
            
            input("\nPress Enter to continue...")
    
    def reports(self):
        """Handle reports"""
        while True:
            self.display_reports_menu()
            choice = input("\nEnter your choice: ").strip()
            
            if choice == '1':
                self.sales_manager.generate_sales_report()
            elif choice == '2':
                self.car_manager.view_all_cars()
            elif choice == '3':
                self.customer_manager.view_all_customers()
            elif choice == '4':
                break
            else:
                print("Invalid choice! Please try again.")
            
            input("\nPress Enter to continue...")
    
    def run(self):
        """Run the main application"""
        print("\n" + "="*60)
        print(" "*10 + "WELCOME TO CAR SHOWROOM MANAGEMENT SYSTEM")
        print("="*60)
        print("\nProject demonstrates:")
        print("✓ Data Structures: Queue, Stack, Binary Search Tree")
        print("✓ DBMS Concepts: CRUD, Relationships, Joins, Transactions")
        print("✓ Python Programming: OOP, File Handling, Error Handling")
        print("="*60)
        input("\nPress Enter to continue...")
        
        while True:
            self.display_main_menu()
            choice = input("\nEnter your choice: ").strip()
            
            if choice == '1':
                self.car_management()
            elif choice == '2':
                self.customer_management()
            elif choice == '3':
                self.sales_and_booking()
            elif choice == '4':
                self.loan_calculator()
            elif choice == '5':
                self.reports()
            elif choice == '6':
                print("\nThank you for using Car Showroom Management System!")
                print("Closing database connection...")
                self.db.close()
                sys.exit(0)
            else:
                print("Invalid choice! Please try again.")
            
            input("\nPress Enter to continue...")


# Entry point
if __name__ == "__main__":
    try:
        system = ShowroomSystem()
        system.run()
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user.")
        print("Exiting...")
    except Exception as e:
        print(f"\nAn error occurred: {str(e)}")
        print("Please contact support.")
