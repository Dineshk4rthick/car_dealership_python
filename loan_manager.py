"""
Loan Management Module
Calculates EMI and manages loan records for customers
"""

from database import Database
from datetime import datetime
import math

class LoanManager:
    def __init__(self, db):
        """Initialize loan manager with database"""
        self.db = db
    
    def calculate_emi(self, principal, annual_rate, tenure_months):
        """
        Calculate EMI using the formula:
        EMI = [P x R x (1+R)^N]/[(1+R)^N-1]
        where:
        P = Principal loan amount
        R = Monthly interest rate (annual rate / 12 / 100)
        N = Tenure in months
        """
        if principal <= 0 or annual_rate <= 0 or tenure_months <= 0:
            return None
        
        monthly_rate = annual_rate / (12 * 100)
        
        if monthly_rate == 0:
            emi = principal / tenure_months
        else:
            emi = (principal * monthly_rate * math.pow(1 + monthly_rate, tenure_months)) / \
                  (math.pow(1 + monthly_rate, tenure_months) - 1)
        
        total_amount = emi * tenure_months
        total_interest = total_amount - principal
        
        return {
            'emi': round(emi, 2),
            'total_amount': round(total_amount, 2),
            'total_interest': round(total_interest, 2),
            'principal': principal,
            'rate': annual_rate,
            'tenure': tenure_months
        }
    
    def calculate_loan_for_car(self, car_price, down_payment, annual_rate, tenure_months):
        """Calculate loan details for a specific car purchase"""
        if down_payment >= car_price:
            return None, "Down payment cannot be greater than or equal to car price!"
        
        principal = car_price - down_payment
        loan_details = self.calculate_emi(principal, annual_rate, tenure_months)
        
        if loan_details:
            loan_details['car_price'] = car_price
            loan_details['down_payment'] = down_payment
            return loan_details, "Loan calculated successfully!"
        else:
            return None, "Invalid loan parameters!"
    
    def record_loan(self, customer_id, car_id, loan_amount, interest_rate, tenure_months, 
                   emi_amount, down_payment):
        """Record a loan taken by customer for car purchase"""
        try:
            # Check if customer and car exist
            customer = self.db.get_customer_by_id(customer_id)
            car = self.db.get_car_by_id(car_id)
            
            if not customer:
                return False, "Customer not found!"
            if not car:
                return False, "Car not found!"
            
            loan_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            total_amount = emi_amount * tenure_months
            
            success = self.db.add_loan(
                customer_id, car_id, loan_amount, interest_rate, 
                tenure_months, emi_amount, down_payment, total_amount, loan_date
            )
            
            if success:
                return True, "Loan recorded successfully!"
            else:
                return False, "Failed to record loan!"
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def get_customer_loans(self, customer_id):
        """Get all loans for a specific customer"""
        return self.db.get_loans_by_customer(customer_id)
    
    def get_all_loans(self):
        """Get all loan records"""
        return self.db.get_all_loans()
    
    def get_loan_summary(self):
        """Get summary of all loans"""
        loans = self.get_all_loans()
        
        if not loans:
            return {
                'total_loans': 0,
                'total_loan_amount': 0,
                'total_interest': 0,
                'average_tenure': 0
            }
        
        total_loans = len(loans)
        total_loan_amount = sum(loan[3] for loan in loans)  # loan_amount column
        total_interest = sum((loan[6] * loan[5]) - loan[3] for loan in loans)  # (emi * tenure) - principal
        average_tenure = sum(loan[5] for loan in loans) / total_loans  # tenure_months column
        
        return {
            'total_loans': total_loans,
            'total_loan_amount': round(total_loan_amount, 2),
            'total_interest': round(total_interest, 2),
            'average_tenure': round(average_tenure, 1)
        }
