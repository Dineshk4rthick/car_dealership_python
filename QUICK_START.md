# Quick Start Guide

## 🚀 How to Run the Project

### Prerequisites
- Python 3.7 or higher installed
- That's it! No other installations needed

### Steps

1. **Open Terminal/Command Prompt**
   - Navigate to project folder:
   ```bash
   cd "c:\Users\Dinesh Karthick\Desktop\placement proj"
   ```

2. **Run the Application**
   
   **GUI Version (Recommended):**
   ```bash
   python gui_main.py
   ```
   
   **Console Version:**
   ```bash
   python main.py
   ```

3. **First Run**
   - Database will be created automatically
   - You'll see confirmation messages
   - Start using the system!

4. **Optional - Load Sample Data**
   ```bash
   python sample_data.py
   ```
   This adds 10 cars, 5 customers, and 3 sales for testing.

## 📁 Project Files

**Core Application:**
- `gui_main.py` - GUI application (Tkinter)
- `main.py` - Console application
- `database.py` - SQLite database operations
- `data_structures.py` - Queue, Stack, BST implementations
- `car_manager.py` - Car inventory management
- `customer_manager.py` - Customer management
- `sales_manager.py` - Sales and booking management

**Documentation:**
- `README.md` - Complete project documentation
- `PROJECT_DOCUMENTATION.md` - Detailed report for evaluation
- `QUICK_START.md` - This file

**Data:**
- `car_showroom.db` - SQLite database (auto-generated)
- `sample_data.py` - Sample data loader

## ✅ Features

### GUI Application
- Dashboard with statistics
- Car management (Add, Edit, Delete, Search, Sort)
- Customer management
- Sales recording
- Booking queue (Queue data structure)
- Reports and analytics

### Console Application
- Menu-driven interface
- All features of GUI version
- Perfect for demonstrations

## 🎯 CRUD Operations Demonstrated

**CREATE:**
- Add cars to inventory
- Register customers
- Record sales

**READ:**
- View all records
- Search with filters
- Generate reports with JOINs

**UPDATE:**
- Modify car details
- Update inventory

**DELETE:**
- Remove cars from inventory

## 🔍 Data Structures in Action

- **Queue (FIFO)** - Customer booking queue
- **Stack (LIFO)** - Recent sales history
- **Binary Search Tree** - Efficient price range searching
- **Sorting** - Bubble sort implementation

## 💡 Tips

1. Use GUI version for better experience
2. Load sample data first for testing
3. Database file is portable - copy it to backup
4. No internet required - works completely offline

## 🆘 Common Issues

**"Python not found"**
- Make sure Python is installed
- Try `python3` instead of `python`

**"ModuleNotFoundError"**
- SQLite and Tkinter come with Python by default
- If missing, reinstall Python with "Install standard library" checked

**Database is locked**
- Close any other programs accessing the database
- Restart the application

## 📞 Need Help?

Check the detailed documentation in:
- `README.md` - Complete features and architecture
- `PROJECT_DOCUMENTATION.md` - Technical details

Enjoy using the Car Showroom Management System! 🚗
