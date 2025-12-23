# Project Documentation for Evaluation

## Car Showroom Management System
### College Project Report

---

## 1. INTRODUCTION

### 1.1 Project Overview
The Car Showroom Management System is a comprehensive Python-based application designed to manage car inventory, customer records, and sales transactions for a car dealership. The system demonstrates practical implementation of core Computer Science concepts including data structures, database management, and object-oriented programming.

### 1.2 Objectives
- Implement custom data structures (Queue, Stack, BST)
- Demonstrate DBMS concepts (CRUD, Relationships, Joins)
- Apply object-oriented programming principles
- Create a user-friendly menu-driven interface
- Maintain data integrity and consistency

---

## 2. SYSTEM REQUIREMENTS

### 2.1 Hardware Requirements
- Processor: Intel Core i3 or equivalent
- RAM: 4GB minimum
- Storage: 100MB free space

### 2.2 Software Requirements
- Operating System: Windows/Linux/macOS
- Python: Version 3.7 or higher
- SQLite: Built-in with Python
- IDE: VS Code, PyCharm, or any Python IDE

---

## 3. SYSTEM ARCHITECTURE

### 3.1 Modular Design
The system follows a modular architecture with six main modules:

1. **database.py** - Database layer
2. **data_structures.py** - Data structures implementation
3. **car_manager.py** - Car operations
4. **customer_manager.py** - Customer operations
5. **sales_manager.py** - Sales and booking operations
6. **main.py** - Application controller

### 3.2 Data Flow
```
User Input → Main Menu → Manager Module → Database Layer → SQLite DB
                ↓                ↓
         Data Structures ← Business Logic
```

---

## 4. DATA STRUCTURES IMPLEMENTATION

### 4.1 Queue (FIFO)
**Purpose:** Managing customer booking queue
**Operations:**
- enqueue() - Add customer to queue
- dequeue() - Remove and process next customer
- peek() - View next customer without removal
**Time Complexity:** O(1) for enqueue, O(n) for dequeue

### 4.2 Stack (LIFO)
**Purpose:** Tracking recent sales history
**Operations:**
- push() - Add sale to stack
- pop() - Remove last sale
- peek() - View top sale
**Time Complexity:** O(1) for all operations

### 4.3 Binary Search Tree
**Purpose:** Efficient price range searching
**Operations:**
- insert() - Add car with price as key
- search_range() - Find cars in price range
- inorder_traversal() - Get sorted list
**Time Complexity:** O(log n) average case

### 4.4 Sorting Algorithm
**Implementation:** Bubble Sort
**Purpose:** Sorting cars by various attributes
**Time Complexity:** O(n²)

---

## 5. DATABASE DESIGN

### 5.1 Entity-Relationship Model

**Entities:**
1. Cars (car_id, brand, model, year, price, color, quantity, status)
2. Customers (customer_id, name, phone, email, address)
3. Sales (sale_id, car_id, customer_id, sale_date, sale_price, payment_mode)

**Relationships:**
- One-to-Many: Cars → Sales
- One-to-Many: Customers → Sales

### 5.2 Normalization
The database is normalized to 3NF:
- 1NF: Atomic values, unique rows
- 2NF: No partial dependencies
- 3NF: No transitive dependencies

### 5.3 SQL Operations Demonstrated
- **CREATE** - Table creation with constraints
- **INSERT** - Adding records
- **SELECT** - Data retrieval with WHERE, JOIN
- **UPDATE** - Modifying records
- **DELETE** - Removing records
- **JOIN** - Combining tables (Sales report)
- **Aggregation** - COUNT, SUM for reports

---

## 6. KEY FEATURES

### 6.1 Car Management
- Complete CRUD operations
- Advanced search using BST
- Multiple sorting options
- Inventory tracking

### 6.2 Customer Management
- Customer registration
- Unique phone number validation
- Search functionality

### 6.3 Sales & Booking
- Queue-based booking system
- Transaction management
- Sales recording with foreign keys
- Recent sales tracking with stack

### 6.4 Reporting
- Sales summary with aggregation
- Revenue calculation
- Inventory status

---

## 7. TESTING

### 7.1 Test Cases

| Test Case | Description | Expected Result | Status |
|-----------|-------------|----------------|--------|
| TC01 | Add car with valid data | Car added successfully | ✓ Pass |
| TC02 | Add duplicate phone customer | Error message shown | ✓ Pass |
| TC03 | Search car by price range | Correct cars displayed | ✓ Pass |
| TC04 | Record sale for sold car | Error: Car not available | ✓ Pass |
| TC05 | Queue operations (FIFO) | Correct order maintained | ✓ Pass |
| TC06 | Stack operations (LIFO) | Last in, first out order | ✓ Pass |

### 7.2 Sample Data
Run `sample_data.py` to populate database with test data.

---

## 8. CONCEPTS DEMONSTRATED

### 8.1 Data Structures
✓ Custom implementation of Queue, Stack, BST
✓ Practical application in real-world scenario
✓ Time complexity analysis

### 8.2 DBMS
✓ Database schema design
✓ Relationships and foreign keys
✓ CRUD operations
✓ Transactions and data integrity
✓ Complex queries with JOINs

### 8.3 Python Programming
✓ Object-oriented design
✓ Modular code structure
✓ Exception handling
✓ File operations
✓ Input validation

### 8.4 Software Engineering
✓ Modular architecture
✓ Separation of concerns
✓ Code reusability
✓ User interface design

---

## 9. ADVANTAGES

1. **Educational Value** - Clear demonstration of core CS concepts
2. **Modular Design** - Easy to understand and extend
3. **Practical Application** - Real-world use case
4. **Complete System** - All basic operations covered
5. **Well Documented** - Comprehensive comments and documentation

---

## 10. LIMITATIONS & FUTURE SCOPE

### 10.1 Current Limitations
- Console-based interface (no GUI)
- Single-user system
- Basic reporting

### 10.2 Future Enhancements
- Graphical User Interface (Tkinter/PyQt)
- Multi-user support with authentication
- Advanced analytics and graphs
- Export to PDF/Excel
- Online booking system
- Integration with payment gateways

---

## 11. CONCLUSION

The Car Showroom Management System successfully demonstrates the integration of data structures, database management, and Python programming concepts. The project provides a solid foundation for understanding how theoretical CS concepts are applied in practical applications.

The system is fully functional, well-documented, and suitable for college project submissions. It showcases programming proficiency, problem-solving skills, and understanding of software development principles.

---

## 12. REFERENCES

1. Data Structures and Algorithms in Python - Michael T. Goodrich
2. Database System Concepts - Silberschatz, Korth, Sudarshan
3. Python Official Documentation - python.org
4. SQLite Documentation - sqlite.org

---

## APPENDIX A: How to Run

1. Install Python 3.7+
2. Navigate to project folder
3. Run: `python sample_data.py` (optional, for sample data)
4. Run: `python main.py`
5. Follow on-screen menu

## APPENDIX B: Code Statistics

- Total Files: 7
- Total Lines of Code: ~1,500+
- Modules: 6
- Classes: 10
- Functions: 50+

---

**Project Developed By:** Dinesh Karthick  
**Academic Year:** 2024-25  
**Course:** Computer Science & Engineering  
**Project Type:** Mini Project / College Assignment

---
