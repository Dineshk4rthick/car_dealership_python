"""Add a test loan for testing the Track feature"""
from database import Database
from loan_manager import LoanManager
from datetime import datetime

db = Database()
lm = LoanManager(db)

# Add a loan for customer 1 (Amit Patel), car 2 (Honda Civic)
# Loan amount: $1000, Interest: 8.5%, Tenure: 6 months
success, msg = lm.record_loan(
    customer_id=3,
    car_id=2, 
    loan_amount=1000.0,
    interest_rate=8.5,
    tenure_months=6,
    emi_amount=170.82,
    down_payment=24000.0
)

print(msg)
db.close()
