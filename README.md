# Car Showroom Management System

A comprehensive **Car Showroom Management System** designed for Computer Science/Engineering college projects. This project demonstrates the practical implementation of **Data Structures**, **DBMS concepts**, and **Python programming**.

---

## 🎓 Project Highlights

### **Data Structures Implemented**
- ✅ **Queue (FIFO)** - Customer booking queue management
- ✅ **Stack (LIFO)** - Recent sales history tracking
- ✅ **Binary Search Tree (BST)** - Efficient car price range searching
- ✅ **Sorting Algorithms** - Bubble sort for organizing car inventory
- ✅ **Search Algorithms** - Linear search implementation

### **DBMS Concepts Demonstrated**
- ✅ **SQLite Database** - Lightweight, zero-configuration database
- ✅ **CRUD Operations** - Create, Read, Update, Delete operations
- ✅ **Table Relationships** - Foreign keys and one-to-many relationships
- ✅ **SQL Joins** - Combining data from multiple tables
- ✅ **Transactions** - COMMIT and ROLLBACK for data integrity
- ✅ **Constraints** - UNIQUE, NOT NULL, PRIMARY KEY, FOREIGN KEY
- ✅ **Aggregation Functions** - COUNT, SUM for reports
- ✅ **Queries** - Complex data retrieval with WHERE, LIKE, ORDER BY

### **Python Features**
- ✅ **Object-Oriented Programming (OOP)** - Classes and encapsulation
- ✅ **Modular Design** - Separated concerns with multiple modules
- ✅ **Exception Handling** - Robust error management
- ✅ **File Handling** - SQLite database file operations

---

## 📁 Project Structure

```
placement proj/
│
├── main.py                 # Console-based application entry point
├── gui_main.py             # GUI application entry point (Tkinter)
├── database.py             # SQLite database operations and SQL queries
├── data_structures.py      # Custom data structures (Queue, Stack, BST)
├── car_manager.py          # Car inventory management
├── customer_manager.py     # Customer registration and management
├── sales_manager.py        # Sales recording and booking queue
├── sample_data.py          # Sample data generator for testing
├── car_showroom.db        # SQLite database (auto-generated)
├── requirements.txt        # Python dependencies (none needed!)
├── README.md              # Project documentation
└── PROJECT_DOCUMENTATION.md # Detailed project report
```

---

## 🚀 Features

### **Dual Interface Options**
- 🖥️ **Console-based Interface** (`main.py`) - Terminal/command-line application
- 🎨 **Graphical User Interface** (`gui_main.py`) - Modern Tkinter GUI with dashboards

### 1. **Car Management**
- Add new cars to inventory
- View all available cars
- Update car details (price, quantity, etc.)
- Delete cars from inventory
- Search cars by brand/model
- **Advanced:** Search by price range using BST
- Sort cars by price, year, or brand

### 2. **Customer Management**
- Register new customers
- View all registered customers
- Search customers by phone number
- Maintain customer database with contact info

### 3. **Sales & Booking System**
- **Queue Implementation:** Add customers to booking queue (FIFO)
- Process bookings in order
- Record car sales with customer details
- **Stack Implementation:** Track recent sales history (LIFO)
- Link sales to customers and cars using foreign keys

### 4. **Reports**
- Sales summary (total sales, revenue, average)
- Inventory status
- Customer list
- Sales history with JOIN queries

---

## 🛠️ Installation & Setup

### **Prerequisites**
- Python 3.7 or higher
- **That's it!** SQLite and Tkinter come pre-installed with Python

### **Installation Steps**

**No installation needed!** All dependencies come with Python.

### **Steps to Run**

1. **Navigate to project folder**
   ```bash
   cd "c:\Users\Dinesh Karthick\Desktop\placement proj"
   ```

2. **(Optional) Add sample data for testing**
   ```bash
   python sample_data.py
   ```

3. **Run the application**
   
   **For GUI Version (Recommended):**
   ```bash
   python gui_main.py
   ```
   
   **For Console Version:**
   ```bash
   python main.py
   ```

4. **The SQLite database will be created automatically** on first run

   You should see:
   ```
   ✓ Connected to SQLite Database
   ✓ Tables created successfully
   ```

The database file `car_showroom.db` will be created in the project folder.

---

## 📖 How to Use

### **Main Menu Options**

```
1. Car Management       - Manage car inventory
2. Customer Management  - Register and view customers
3. Sales & Booking      - Record sales and manage booking queue
4. Reports              - View sales and inventory reports
5. Exit                 - Close the application
```

### **Example Workflow**

1. **Add Cars to Inventory**
   - Navigate to Car Management → Add New Car
   - Enter brand, model, year, price, color, quantity

2. **Register Customers**
   - Navigate to Customer Management → Add New Customer
   - Enter name, phone, email, address

3. **Add to Booking Queue (Queue Data Structure)**
   - Navigate to Sales & Booking → Add to Booking Queue
   - Customers are queued in FIFO order

4. **Record Sales**
   - Navigate to Sales & Booking → Record Sale
   - Select car and customer
   - Sale is recorded in database and added to recent sales stack

5. **View Reports**
   - Navigate to Reports → Sales Report
   - See total sales, revenue, and statistics

---

## 🔍 Data Structures in Action

### **Queue (FIFO) - Booking Queue**
```python
# Customers are added to queue
booking_queue.enqueue(customer)

# Processed in FIFO order
next_customer = booking_queue.dequeue()
```

### **Stack (LIFO) - Recent Sales**
```python
# Sales pushed to stack
recent_sales.push(sale_record)

# View most recent first
last_sale = recent_sales.pop()
```

### **Binary Search Tree - Price Search**
```python
# Build BST with car prices as keys
bst.insert(price, car_data)

# Efficient range search
cars = bst.search_range(min_price, max_price)
```

---

## 🗄️ Database Schema (SQLite)

### **Cars Table**
| Column    | Type    | Constraints                    |
|-----------|---------|--------------------------------|
| car_id    | INTEGER | PRIMARY KEY, AUTOINCREMENT     |
| brand     | TEXT    | NOT NULL                       |
| model     | TEXT    | NOT NULL                       |
| year      | INTEGER | NOT NULL                       |
| price     | REAL    | NOT NULL                       |
| color     | TEXT    |                                |
| quantity  | INTEGER | DEFAULT 1                      |
| status    | TEXT    | DEFAULT 'Available'            |

### **Customers Table**
| Column       | Type    | Constraints                    |
|--------------|---------|--------------------------------|
| customer_id  | INTEGER | PRIMARY KEY, AUTOINCREMENT     |
| name         | TEXT    | NOT NULL                       |
| phone        | TEXT    | NOT NULL, UNIQUE               |
| email        | TEXT    |                                |
| address      | TEXT    |                                |

### **Sales Table**
| Column       | Type    | Constraints                              |
|--------------|---------|------------------------------------------|
| sale_id      | INTEGER | PRIMARY KEY, AUTOINCREMENT              |
| car_id       | INTEGER | FOREIGN KEY → cars(car_id)              |
| customer_id  | INTEGER | FOREIGN KEY → customers(customer_id)    |
| sale_date    | TEXT    | NOT NULL                                |
| sale_price   | REAL    | NOT NULL                                |
| payment_mode | TEXT    |                                         |

**Relationship:** One-to-Many (Cars → Sales, Customers → Sales)

---

## 💡 Key Learning Outcomes

This project demonstrates:

1. **Data Structure Implementation** - Real-world usage of Queue, Stack, and BST
2. **Database Design** - Normalized tables with relationships (SQLite)
3. **SQL Proficiency** - Complex queries with JOINs and aggregations
4. **Python OOP** - Clean, modular, maintainable code
5. **GUI Development** - Modern Tkinter interface
6. **System Design** - Menu-driven architecture
7. **Error Handling** - Robust exception management
8. **User Experience** - Interactive console and GUI interfaces

---

## 🎯 Suitable For

- ✅ Computer Science/Engineering college projects
- ✅ Data Structures course assignments
- ✅ Database Management Systems (DBMS) projects
- ✅ Python programming demonstrations
- ✅ Software Engineering project work
- ✅ Mini-projects and final year projects

---

## 📝 Future Enhancements (Optional)

- ✅ **GUI using Tkinter** - Already implemented!
- Export reports to PDF/Excel
- Add user authentication system
- Implement more advanced search filters
- Add car images and detailed specifications
- Email notifications for bookings
- Integration with payment gateways
- Web-based interface using Flask/Django

---

## 👨‍💻 Author

**Dinesh Karthick**  
Computer Science/Engineering Student

---

## 📄 License

This project is created for educational purposes and is free to use for college projects.

---

## 🙏 Acknowledgments

This project demonstrates key concepts from:
- Data Structures and Algorithms
- Database Management Systems
- Object-Oriented Programming
- Software Engineering

---

## 📞 Support

For queries or issues, feel free to reach out or create an issue in the repository.

**Happy Coding! 🚗💻**
