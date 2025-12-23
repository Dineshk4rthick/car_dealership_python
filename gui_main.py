"""
Car Showroom Management System - GUI Version
Modern Tkinter-based graphical interface
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, simpledialog
from database import Database
from data_structures import Queue, Stack, BinarySearchTree, bubble_sort
from loan_manager import LoanManager
from datetime import datetime

class ShowroomGUI:
    def __init__(self, root):
        """Initialize the GUI application"""
        self.root = root
        self.root.title("Car Showroom Management System")
        self.root.geometry("1200x700")
        self.root.configure(bg='#f0f0f0')
        
        # Initialize database
        self.db = Database()
        
        # Initialize managers
        self.loan_manager = LoanManager(self.db)
        
        # Initialize data structures
        self.booking_queue = Queue()
        self.recent_sales_stack = Stack()
        
        # Setup UI
        self.setup_styles()
        self.create_main_layout()
        self.show_home_page()
    
    def setup_styles(self):
        """Configure custom styles"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Button styles
        style.configure('Main.TButton', font=('Arial', 11), padding=10)
        style.configure('Nav.TButton', font=('Arial', 10, 'bold'), padding=8)
        style.configure('Action.TButton', font=('Arial', 10), padding=5)
        
        # Frame styles
        style.configure('Card.TFrame', background='white', relief='raised')
        style.configure('Sidebar.TFrame', background='#2c3e50')
        
        # Label styles
        style.configure('Title.TLabel', font=('Arial', 20, 'bold'), background='white')
        style.configure('Subtitle.TLabel', font=('Arial', 12), background='white')
        style.configure('Nav.TLabel', font=('Arial', 11, 'bold'), background='#2c3e50', foreground='white')
    
    def create_main_layout(self):
        """Create the main layout with sidebar and content area"""
        # Sidebar
        self.sidebar = ttk.Frame(self.root, style='Sidebar.TFrame', width=250)
        self.sidebar.pack(side=tk.LEFT, fill=tk.Y)
        self.sidebar.pack_propagate(False)
        
        # Logo/Title
        title_frame = tk.Frame(self.sidebar, bg='#34495e', height=80)
        title_frame.pack(fill=tk.X)
        tk.Label(title_frame, text="🚗 CAR SHOWROOM", font=('Arial', 14, 'bold'), 
                 bg='#34495e', fg='white').pack(pady=20)
        
        # Navigation buttons
        self.nav_buttons = []
        nav_items = [
            ("🏠 Home", self.show_home_page),
            ("🚗 Car Management", self.show_car_management),
            ("👥 Customers", self.show_customer_management),
            ("💰 Sales & Booking", self.show_sales_management),
            ("� Loan Calculator", self.show_loan_calculator),
            ("�📊 Reports", self.show_reports),
        ]
        
        for text, command in nav_items:
            btn = tk.Button(self.sidebar, text=text, font=('Arial', 11, 'bold'),
                          bg='#2c3e50', fg='white', bd=0, pady=15, cursor='hand2',
                          command=command, anchor='w', padx=20)
            btn.pack(fill=tk.X, pady=2)
            self.nav_buttons.append(btn)
        
        # Content area
        self.content_area = ttk.Frame(self.root, style='Card.TFrame')
        self.content_area.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    def clear_content(self):
        """Clear the content area"""
        for widget in self.content_area.winfo_children():
            widget.destroy()
    
    def show_home_page(self):
        """Display home page with statistics"""
        self.clear_content()
        
        # Title
        title = ttk.Label(self.content_area, text="Dashboard", style='Title.TLabel')
        title.pack(pady=20)
        
        # Statistics cards
        stats_frame = ttk.Frame(self.content_area)
        stats_frame.pack(fill=tk.X, padx=20)
        
        # Get statistics
        total_cars = len(self.db.get_all_cars())
        total_customers = len(self.db.get_all_customers())
        sales_data = self.db.get_sales_report()
        total_sales = sales_data[0] if sales_data[0] else 0
        total_revenue = sales_data[1] if sales_data[1] else 0
        
        # Create stat cards
        stats = [
            ("Total Cars", total_cars, "#3498db"),
            ("Total Customers", total_customers, "#2ecc71"),
            ("Total Sales", total_sales, "#e74c3c"),
            ("Revenue", f"${total_revenue:,.2f}", "#f39c12")
        ]
        
        for i, (label, value, color) in enumerate(stats):
            card = tk.Frame(stats_frame, bg=color, width=250, height=120)
            card.grid(row=0, column=i, padx=10, pady=10, sticky='ew')
            card.grid_propagate(False)
            
            tk.Label(card, text=str(value), font=('Arial', 24, 'bold'), 
                    bg=color, fg='white').pack(pady=10)
            tk.Label(card, text=label, font=('Arial', 12), 
                    bg=color, fg='white').pack()
        
        stats_frame.columnconfigure((0,1,2,3), weight=1)
        
        # Welcome message
        welcome_frame = tk.Frame(self.content_area, bg='white')
        welcome_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        tk.Label(welcome_frame, text="Welcome to Car Showroom Management System", 
                font=('Arial', 16, 'bold'), bg='white').pack(pady=20)
        
        features = [
            "✓ Manage car inventory with advanced search (BST)",
            "✓ Customer registration and tracking",
            "✓ Booking queue management (Queue - FIFO)",
            "✓ Sales recording with history (Stack - LIFO)",
            "✓ Comprehensive reports and analytics",
            "✓ Data structures: Queue, Stack, Binary Search Tree",
            "✓ Database: SQLite with CRUD operations and JOINs"
        ]
        
        for feature in features:
            tk.Label(welcome_frame, text=feature, font=('Arial', 11), 
                    bg='white', anchor='w').pack(anchor='w', padx=40, pady=3)
    
    def show_car_management(self):
        """Display car management interface"""
        self.clear_content()
        
        title = ttk.Label(self.content_area, text="Car Management", style='Title.TLabel')
        title.pack(pady=20)
        
        # Button frame
        btn_frame = ttk.Frame(self.content_area)
        btn_frame.pack(fill=tk.X, padx=20, pady=10)
        
        ttk.Button(btn_frame, text="➕ Add Car", style='Action.TButton',
                  command=self.add_car_dialog).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="✏️ Update Car", style='Action.TButton',
                  command=self.update_car_dialog).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="🗑️ Delete Car", style='Action.TButton',
                  command=self.delete_car_dialog).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="🔍 Search", style='Action.TButton',
                  command=self.search_car_dialog).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="💲 Price Range (BST)", style='Action.TButton',
                  command=self.search_price_range_dialog).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="🔄 Refresh", style='Action.TButton',
                  command=self.refresh_car_list).pack(side=tk.LEFT, padx=5)
        
        # Treeview for cars
        tree_frame = ttk.Frame(self.content_area)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Scrollbars
        vsb = ttk.Scrollbar(tree_frame, orient="vertical")
        hsb = ttk.Scrollbar(tree_frame, orient="horizontal")
        
        self.car_tree = ttk.Treeview(tree_frame, 
                                     columns=("ID", "Brand", "Model", "Year", "Price", "Color", "Qty", "Status"),
                                     show='headings',
                                     yscrollcommand=vsb.set,
                                     xscrollcommand=hsb.set)
        
        vsb.config(command=self.car_tree.yview)
        hsb.config(command=self.car_tree.xview)
        
        # Configure columns
        columns = {
            "ID": 50, "Brand": 120, "Model": 120, "Year": 70,
            "Price": 100, "Color": 80, "Qty": 50, "Status": 80
        }
        
        for col, width in columns.items():
            self.car_tree.heading(col, text=col)
            self.car_tree.column(col, width=width, anchor='center')
        
        # Grid layout
        self.car_tree.grid(row=0, column=0, sticky='nsew')
        vsb.grid(row=0, column=1, sticky='ns')
        hsb.grid(row=1, column=0, sticky='ew')
        
        tree_frame.grid_rowconfigure(0, weight=1)
        tree_frame.grid_columnconfigure(0, weight=1)
        
        # Load data
        self.refresh_car_list()
    
    def refresh_car_list(self):
        """Refresh car list in treeview"""
        for item in self.car_tree.get_children():
            self.car_tree.delete(item)
        
        cars = self.db.get_all_cars()
        for car in cars:
            self.car_tree.insert("", tk.END, values=(
                car[0], car[1], car[2], car[3], f"${car[4]:.2f}", 
                car[5], car[6], car[7]
            ))
    
    def add_car_dialog(self):
        """Dialog to add a new car"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Add New Car")
        dialog.geometry("400x450")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Center the dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (dialog.winfo_width() // 2)
        y = (dialog.winfo_screenheight() // 2) - (dialog.winfo_height() // 2)
        dialog.geometry(f"+{x}+{y}")
        
        # Form
        ttk.Label(dialog, text="Add New Car", font=('Arial', 14, 'bold')).pack(pady=15)
        
        form_frame = ttk.Frame(dialog)
        form_frame.pack(padx=30, pady=10, fill=tk.BOTH, expand=True)
        
        fields = {}
        labels = ["Brand", "Model", "Year", "Price", "Color", "Quantity"]
        
        for i, label in enumerate(labels):
            ttk.Label(form_frame, text=f"{label}:", font=('Arial', 10)).grid(
                row=i, column=0, sticky='w', pady=8)
            entry = ttk.Entry(form_frame, width=25, font=('Arial', 10))
            entry.grid(row=i, column=1, pady=8, padx=10)
            fields[label] = entry
        
        def submit():
            try:
                brand = fields["Brand"].get().strip()
                model = fields["Model"].get().strip()
                year = int(fields["Year"].get())
                price = float(fields["Price"].get())
                color = fields["Color"].get().strip()
                quantity = int(fields["Quantity"].get())
                
                if not brand or not model:
                    messagebox.showerror("Error", "Brand and Model are required!")
                    return
                
                success, message = self.db.add_car(brand, model, year, price, color, quantity)
                if success:
                    messagebox.showinfo("Success", message)
                    dialog.destroy()
                    self.refresh_car_list()
                else:
                    messagebox.showerror("Error", message)
            except ValueError:
                messagebox.showerror("Error", "Invalid input! Check data types.")
        
        btn_frame = ttk.Frame(dialog)
        btn_frame.pack(pady=15)
        
        ttk.Button(btn_frame, text="Add Car", command=submit, style='Main.TButton').pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Cancel", command=dialog.destroy, style='Main.TButton').pack(side=tk.LEFT, padx=5)
    
    def update_car_dialog(self):
        """Dialog to update a car"""
        selection = self.car_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a car to update!")
            return
        
        car_id = self.car_tree.item(selection[0])['values'][0]
        car = self.db.get_car_by_id(car_id)
        
        if not car:
            messagebox.showerror("Error", "Car not found!")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Update Car")
        dialog.geometry("400x450")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Center dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (dialog.winfo_width() // 2)
        y = (dialog.winfo_screenheight() // 2) - (dialog.winfo_height() // 2)
        dialog.geometry(f"+{x}+{y}")
        
        ttk.Label(dialog, text=f"Update Car (ID: {car_id})", font=('Arial', 14, 'bold')).pack(pady=15)
        
        form_frame = ttk.Frame(dialog)
        form_frame.pack(padx=30, pady=10, fill=tk.BOTH, expand=True)
        
        fields = {}
        labels = ["Brand", "Model", "Year", "Price", "Color", "Quantity"]
        values = [car[1], car[2], car[3], car[4], car[5], car[6]]
        
        for i, (label, value) in enumerate(zip(labels, values)):
            ttk.Label(form_frame, text=f"{label}:", font=('Arial', 10)).grid(
                row=i, column=0, sticky='w', pady=8)
            entry = ttk.Entry(form_frame, width=25, font=('Arial', 10))
            entry.insert(0, str(value))
            entry.grid(row=i, column=1, pady=8, padx=10)
            fields[label] = entry
        
        def submit():
            try:
                brand = fields["Brand"].get().strip()
                model = fields["Model"].get().strip()
                year = int(fields["Year"].get())
                price = float(fields["Price"].get())
                color = fields["Color"].get().strip()
                quantity = int(fields["Quantity"].get())
                
                success, message = self.db.update_car(car_id, brand, model, year, price, color, quantity)
                if success:
                    messagebox.showinfo("Success", message)
                    dialog.destroy()
                    self.refresh_car_list()
                else:
                    messagebox.showerror("Error", message)
            except ValueError:
                messagebox.showerror("Error", "Invalid input!")
        
        btn_frame = ttk.Frame(dialog)
        btn_frame.pack(pady=15)
        
        ttk.Button(btn_frame, text="Update", command=submit, style='Main.TButton').pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Cancel", command=dialog.destroy, style='Main.TButton').pack(side=tk.LEFT, padx=5)
    
    def delete_car_dialog(self):
        """Delete selected car"""
        selection = self.car_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a car to delete!")
            return
        
        car_id = self.car_tree.item(selection[0])['values'][0]
        car = self.db.get_car_by_id(car_id)
        
        if not car:
            messagebox.showerror("Error", "Car not found!")
            return
        
        confirm = messagebox.askyesno("Confirm Delete", 
                                     f"Delete {car[1]} {car[2]}?")
        if confirm:
            success, message = self.db.delete_car(car_id)
            if success:
                messagebox.showinfo("Success", message)
                self.refresh_car_list()
            else:
                messagebox.showerror("Error", message)
    
    def search_car_dialog(self):
        """Search cars by brand/model"""
        keyword = simpledialog.askstring("Search Cars", "Enter brand or model:")
        if keyword:
            cars = self.db.search_cars(keyword)
            
            # Clear and show results
            for item in self.car_tree.get_children():
                self.car_tree.delete(item)
            
            for car in cars:
                self.car_tree.insert("", tk.END, values=(
                    car[0], car[1], car[2], car[3], f"${car[4]:.2f}", 
                    car[5], car[6], car[7]
                ))
            
            messagebox.showinfo("Search Results", f"Found {len(cars)} car(s)")
    
    def search_price_range_dialog(self):
        """Search cars by price range using BST"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Search by Price Range (BST)")
        dialog.geometry("350x200")
        dialog.transient(self.root)
        dialog.grab_set()
        
        ttk.Label(dialog, text="Search by Price Range", font=('Arial', 14, 'bold')).pack(pady=15)
        
        form_frame = ttk.Frame(dialog)
        form_frame.pack(padx=30, pady=10)
        
        ttk.Label(form_frame, text="Minimum Price:", font=('Arial', 10)).grid(row=0, column=0, sticky='w', pady=8)
        min_entry = ttk.Entry(form_frame, width=20, font=('Arial', 10))
        min_entry.grid(row=0, column=1, pady=8, padx=10)
        
        ttk.Label(form_frame, text="Maximum Price:", font=('Arial', 10)).grid(row=1, column=0, sticky='w', pady=8)
        max_entry = ttk.Entry(form_frame, width=20, font=('Arial', 10))
        max_entry.grid(row=1, column=1, pady=8, padx=10)
        
        def search():
            try:
                min_price = float(min_entry.get())
                max_price = float(max_entry.get())
                
                if min_price > max_price:
                    messagebox.showerror("Error", "Min price cannot be greater than max price!")
                    return
                
                # Build BST
                bst = BinarySearchTree()
                all_cars = self.db.get_all_cars()
                for car in all_cars:
                    bst.insert(car[4], car)
                
                # Search range
                results = bst.search_range(min_price, max_price)
                
                # Display results
                for item in self.car_tree.get_children():
                    self.car_tree.delete(item)
                
                for price, car in results:
                    self.car_tree.insert("", tk.END, values=(
                        car[0], car[1], car[2], car[3], f"${car[4]:.2f}", 
                        car[5], car[6], car[7]
                    ))
                
                messagebox.showinfo("Search Results", f"Found {len(results)} car(s) in range ${min_price}-${max_price}")
                dialog.destroy()
            except ValueError:
                messagebox.showerror("Error", "Invalid price input!")
        
        ttk.Button(dialog, text="Search", command=search, style='Main.TButton').pack(pady=10)
    
    def show_customer_management(self):
        """Display customer management interface"""
        self.clear_content()
        
        title = ttk.Label(self.content_area, text="Customer Management", style='Title.TLabel')
        title.pack(pady=20)
        
        # Buttons
        btn_frame = ttk.Frame(self.content_area)
        btn_frame.pack(fill=tk.X, padx=20, pady=10)
        
        ttk.Button(btn_frame, text="➕ Add Customer", style='Action.TButton',
                  command=self.add_customer_dialog).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="🔍 Search", style='Action.TButton',
                  command=self.search_customer_dialog).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="🔄 Refresh", style='Action.TButton',
                  command=self.refresh_customer_list).pack(side=tk.LEFT, padx=5)
        
        # Treeview
        tree_frame = ttk.Frame(self.content_area)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        vsb = ttk.Scrollbar(tree_frame, orient="vertical")
        hsb = ttk.Scrollbar(tree_frame, orient="horizontal")
        
        self.customer_tree = ttk.Treeview(tree_frame,
                                         columns=("ID", "Name", "Phone", "Email", "Address"),
                                         show='headings',
                                         yscrollcommand=vsb.set,
                                         xscrollcommand=hsb.set)
        
        vsb.config(command=self.customer_tree.yview)
        hsb.config(command=self.customer_tree.xview)
        
        columns = {"ID": 50, "Name": 150, "Phone": 120, "Email": 200, "Address": 200}
        for col, width in columns.items():
            self.customer_tree.heading(col, text=col)
            self.customer_tree.column(col, width=width, anchor='center')
        
        self.customer_tree.grid(row=0, column=0, sticky='nsew')
        vsb.grid(row=0, column=1, sticky='ns')
        hsb.grid(row=1, column=0, sticky='ew')
        
        tree_frame.grid_rowconfigure(0, weight=1)
        tree_frame.grid_columnconfigure(0, weight=1)
        
        self.refresh_customer_list()
    
    def refresh_customer_list(self):
        """Refresh customer list"""
        for item in self.customer_tree.get_children():
            self.customer_tree.delete(item)
        
        customers = self.db.get_all_customers()
        for customer in customers:
            self.customer_tree.insert("", tk.END, values=(
                customer[0], customer[1], customer[2],
                customer[3] if customer[3] else "N/A",
                customer[4] if customer[4] else "N/A"
            ))
    
    def add_customer_dialog(self):
        """Dialog to add new customer"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Add New Customer")
        dialog.geometry("400x400")
        dialog.transient(self.root)
        dialog.grab_set()
        
        ttk.Label(dialog, text="Add New Customer", font=('Arial', 14, 'bold')).pack(pady=15)
        
        form_frame = ttk.Frame(dialog)
        form_frame.pack(padx=30, pady=10, fill=tk.BOTH, expand=True)
        
        fields = {}
        labels = ["Name", "Phone", "Email", "Address"]
        
        for i, label in enumerate(labels):
            ttk.Label(form_frame, text=f"{label}:", font=('Arial', 10)).grid(
                row=i, column=0, sticky='w', pady=8)
            entry = ttk.Entry(form_frame, width=25, font=('Arial', 10))
            entry.grid(row=i, column=1, pady=8, padx=10)
            fields[label] = entry
        
        def submit():
            name = fields["Name"].get().strip()
            phone = fields["Phone"].get().strip()
            email = fields["Email"].get().strip()
            address = fields["Address"].get().strip()
            
            if not name or not phone:
                messagebox.showerror("Error", "Name and Phone are required!")
                return
            
            success, message = self.db.add_customer(name, phone, email, address)
            if success:
                messagebox.showinfo("Success", message)
                dialog.destroy()
                self.refresh_customer_list()
            else:
                messagebox.showerror("Error", message)
        
        btn_frame = ttk.Frame(dialog)
        btn_frame.pack(pady=15)
        
        ttk.Button(btn_frame, text="Add Customer", command=submit, style='Main.TButton').pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Cancel", command=dialog.destroy, style='Main.TButton').pack(side=tk.LEFT, padx=5)
    
    def search_customer_dialog(self):
        """Search customer by phone"""
        phone = simpledialog.askstring("Search Customer", "Enter phone number:")
        if phone:
            customer = self.db.search_customer_by_phone(phone)
            
            if customer:
                for item in self.customer_tree.get_children():
                    self.customer_tree.delete(item)
                
                self.customer_tree.insert("", tk.END, values=(
                    customer[0], customer[1], customer[2],
                    customer[3] if customer[3] else "N/A",
                    customer[4] if customer[4] else "N/A"
                ))
                messagebox.showinfo("Found", f"Customer found: {customer[1]}")
            else:
                messagebox.showwarning("Not Found", "Customer not found!")
    
    def show_sales_management(self):
        """Display sales and booking interface"""
        self.clear_content()
        
        title = ttk.Label(self.content_area, text="Sales & Booking Management", style='Title.TLabel')
        title.pack(pady=20)
        
        # Notebook for tabs
        notebook = ttk.Notebook(self.content_area)
        notebook.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Tab 1: Booking Queue
        queue_frame = ttk.Frame(notebook)
        notebook.add(queue_frame, text="Booking Queue")
        
        btn_frame1 = ttk.Frame(queue_frame)
        btn_frame1.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Button(btn_frame1, text="➕ Add to Queue", style='Action.TButton',
                  command=self.add_to_queue_dialog).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame1, text="▶️ Process Next", style='Action.TButton',
                  command=self.process_queue).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame1, text="🔄 Refresh", style='Action.TButton',
                  command=self.refresh_queue).pack(side=tk.LEFT, padx=5)
        
        self.queue_text = scrolledtext.ScrolledText(queue_frame, height=20, font=('Courier', 10))
        self.queue_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Tab 2: Record Sale
        sale_frame = ttk.Frame(notebook)
        notebook.add(sale_frame, text="Record Sale")
        
        ttk.Button(sale_frame, text="💰 Record New Sale", style='Main.TButton',
                  command=self.record_sale_dialog).pack(pady=20)
        
        # Tab 3: Sales History
        history_frame = ttk.Frame(notebook)
        notebook.add(history_frame, text="Sales History")
        
        btn_frame3 = ttk.Frame(history_frame)
        btn_frame3.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Button(btn_frame3, text="🔄 Refresh", style='Action.TButton',
                  command=self.refresh_sales_history).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame3, text="📊 Recent Sales (Stack)", style='Action.TButton',
                  command=self.view_recent_sales).pack(side=tk.LEFT, padx=5)
        
        # Treeview for sales
        tree_frame = ttk.Frame(history_frame)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        vsb = ttk.Scrollbar(tree_frame, orient="vertical")
        
        self.sales_tree = ttk.Treeview(tree_frame,
                                      columns=("ID", "Brand", "Model", "Customer", "Date", "Price", "Payment"),
                                      show='headings',
                                      yscrollcommand=vsb.set)
        
        vsb.config(command=self.sales_tree.yview)
        
        columns = {"ID": 50, "Brand": 100, "Model": 100, "Customer": 120, 
                  "Date": 150, "Price": 100, "Payment": 80}
        for col, width in columns.items():
            self.sales_tree.heading(col, text=col)
            self.sales_tree.column(col, width=width, anchor='center')
        
        self.sales_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        vsb.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Initial refresh
        self.refresh_queue()
        self.refresh_sales_history()
    
    def add_to_queue_dialog(self):
        """Add customer to booking queue"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Add to Booking Queue")
        dialog.geometry("400x300")
        dialog.transient(self.root)
        dialog.grab_set()
        
        ttk.Label(dialog, text="Add to Booking Queue", font=('Arial', 14, 'bold')).pack(pady=15)
        
        form_frame = ttk.Frame(dialog)
        form_frame.pack(padx=30, pady=10)
        
        ttk.Label(form_frame, text="Customer Name:", font=('Arial', 10)).grid(row=0, column=0, sticky='w', pady=8)
        name_entry = ttk.Entry(form_frame, width=25, font=('Arial', 10))
        name_entry.grid(row=0, column=1, pady=8, padx=10)
        
        ttk.Label(form_frame, text="Phone:", font=('Arial', 10)).grid(row=1, column=0, sticky='w', pady=8)
        phone_entry = ttk.Entry(form_frame, width=25, font=('Arial', 10))
        phone_entry.grid(row=1, column=1, pady=8, padx=10)
        
        ttk.Label(form_frame, text="Car Preference:", font=('Arial', 10)).grid(row=2, column=0, sticky='w', pady=8)
        pref_entry = ttk.Entry(form_frame, width=25, font=('Arial', 10))
        pref_entry.grid(row=2, column=1, pady=8, padx=10)
        
        def submit():
            name = name_entry.get().strip()
            phone = phone_entry.get().strip()
            preference = pref_entry.get().strip()
            
            if not name or not phone:
                messagebox.showerror("Error", "Name and Phone are required!")
                return
            
            booking = {
                'customer_name': name,
                'customer_phone': phone,
                'car_preference': preference,
                'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            self.booking_queue.enqueue(booking)
            messagebox.showinfo("Success", f"Added {name} to queue!\nPosition: {self.booking_queue.size()}")
            dialog.destroy()
            self.refresh_queue()
        
        ttk.Button(dialog, text="Add to Queue", command=submit, style='Main.TButton').pack(pady=15)
    
    def refresh_queue(self):
        """Refresh booking queue display"""
        self.queue_text.delete('1.0', tk.END)
        
        if self.booking_queue.is_empty():
            self.queue_text.insert(tk.END, "Booking queue is empty!")
            return
        
        self.queue_text.insert(tk.END, f"=== Booking Queue (FIFO) ===\n")
        self.queue_text.insert(tk.END, f"Total bookings: {self.booking_queue.size()}\n\n")
        self.queue_text.insert(tk.END, f"{'Pos':<5} {'Customer':<20} {'Phone':<15} {'Preference':<20} {'Time':<20}\n")
        self.queue_text.insert(tk.END, "="*90 + "\n")
        
        bookings = self.booking_queue.display()
        for i, booking in enumerate(bookings, 1):
            self.queue_text.insert(tk.END, 
                f"{i:<5} {booking['customer_name']:<20} {booking['customer_phone']:<15} "
                f"{booking['car_preference']:<20} {booking['timestamp']:<20}\n")
    
    def process_queue(self):
        """Process next booking from queue"""
        if self.booking_queue.is_empty():
            messagebox.showinfo("Info", "Queue is empty!")
            return
        
        booking = self.booking_queue.dequeue()
        messagebox.showinfo("Processing Booking", 
                          f"Customer: {booking['customer_name']}\n"
                          f"Phone: {booking['customer_phone']}\n"
                          f"Preference: {booking['car_preference']}\n\n"
                          f"Remaining in queue: {self.booking_queue.size()}")
        self.refresh_queue()
    
    def record_sale_dialog(self):
        """Dialog to record a sale"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Record Sale")
        dialog.geometry("450x400")
        dialog.transient(self.root)
        dialog.grab_set()
        
        ttk.Label(dialog, text="Record New Sale", font=('Arial', 14, 'bold')).pack(pady=15)
        
        form_frame = ttk.Frame(dialog)
        form_frame.pack(padx=30, pady=10)
        
        ttk.Label(form_frame, text="Customer Phone:", font=('Arial', 10)).grid(row=0, column=0, sticky='w', pady=8)
        phone_entry = ttk.Entry(form_frame, width=25, font=('Arial', 10))
        phone_entry.grid(row=0, column=1, pady=8, padx=10)
        
        ttk.Label(form_frame, text="Car ID:", font=('Arial', 10)).grid(row=1, column=0, sticky='w', pady=8)
        car_entry = ttk.Entry(form_frame, width=25, font=('Arial', 10))
        car_entry.grid(row=1, column=1, pady=8, padx=10)
        
        ttk.Label(form_frame, text="Sale Price:", font=('Arial', 10)).grid(row=2, column=0, sticky='w', pady=8)
        price_entry = ttk.Entry(form_frame, width=25, font=('Arial', 10))
        price_entry.grid(row=2, column=1, pady=8, padx=10)
        
        ttk.Label(form_frame, text="Payment Mode:", font=('Arial', 10)).grid(row=3, column=0, sticky='w', pady=8)
        payment_var = tk.StringVar(value="Cash")
        payment_combo = ttk.Combobox(form_frame, textvariable=payment_var, 
                                    values=["Cash", "Card", "Loan"], width=23, font=('Arial', 10))
        payment_combo.grid(row=3, column=1, pady=8, padx=10)
        
        def submit():
            try:
                phone = phone_entry.get().strip()
                car_id = int(car_entry.get())
                sale_price = float(price_entry.get())
                payment_mode = payment_var.get()
                
                # Check customer
                customer = self.db.search_customer_by_phone(phone)
                if not customer:
                    create = messagebox.askyesno("Customer Not Found", 
                                               "Customer not registered. Create new customer?")
                    if not create:
                        return
                    
                    name = simpledialog.askstring("New Customer", "Enter customer name:")
                    if not name:
                        return
                    
                    success, msg = self.db.add_customer(name, phone, "", "")
                    if not success:
                        messagebox.showerror("Error", msg)
                        return
                    customer = self.db.search_customer_by_phone(phone)
                
                # Record sale
                success, message = self.db.record_sale(car_id, customer[0], sale_price, payment_mode)
                
                if success:
                    # Add to stack
                    car = self.db.get_car_by_id(car_id)
                    if car:
                        sale_record = {
                            'car': f"{car[1]} {car[2]}",
                            'customer': customer[1],
                            'price': sale_price,
                            'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        }
                        self.recent_sales_stack.push(sale_record)
                    
                    messagebox.showinfo("Success", message)
                    dialog.destroy()
                    self.refresh_sales_history()
                else:
                    messagebox.showerror("Error", message)
            
            except ValueError:
                messagebox.showerror("Error", "Invalid input! Check data types.")
            except Exception as e:
                messagebox.showerror("Error", str(e))
        
        ttk.Button(dialog, text="Record Sale", command=submit, style='Main.TButton').pack(pady=20)
    
    def refresh_sales_history(self):
        """Refresh sales history"""
        for item in self.sales_tree.get_children():
            self.sales_tree.delete(item)
        
        sales = self.db.get_all_sales()
        for sale in sales:
            self.sales_tree.insert("", tk.END, values=(
                sale[0], sale[1], sale[2], sale[3], sale[4], 
                f"${sale[5]:.2f}", sale[6]
            ))
    
    def view_recent_sales(self):
        """View recent sales from stack"""
        if self.recent_sales_stack.is_empty():
            messagebox.showinfo("Info", "No recent sales in this session!")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Recent Sales (Stack - LIFO)")
        dialog.geometry("700x400")
        dialog.transient(self.root)
        
        ttk.Label(dialog, text=f"Recent Sales (Stack - LIFO)", font=('Arial', 14, 'bold')).pack(pady=15)
        ttk.Label(dialog, text=f"Total: {self.recent_sales_stack.size()}", font=('Arial', 11)).pack()
        
        text = scrolledtext.ScrolledText(dialog, height=15, font=('Courier', 10))
        text.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        text.insert(tk.END, f"{'#':<5} {'Car':<25} {'Customer':<20} {'Price':<12} {'Date':<20}\n")
        text.insert(tk.END, "="*85 + "\n")
        
        sales = self.recent_sales_stack.display()
        for i, sale in enumerate(reversed(sales), 1):
            text.insert(tk.END, 
                f"{i:<5} {sale['car']:<25} {sale['customer']:<20} "
                f"${sale['price']:<11.2f} {sale['date']:<20}\n")
    
    def show_loan_calculator(self):
        """Display loan calculator and loan management"""
        self.clear_content()
        
        title = ttk.Label(self.content_area, text="Loan Calculator & Management", style='Title.TLabel')
        title.pack(pady=20)
        
        # Create notebook for tabs
        notebook = ttk.Notebook(self.content_area)
        notebook.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Tab 1: EMI Calculator
        calc_frame = ttk.Frame(notebook)
        notebook.add(calc_frame, text='EMI Calculator')
        self.create_emi_calculator(calc_frame)
        
        # Tab 2: Record Loan
        loan_frame = ttk.Frame(notebook)
        notebook.add(loan_frame, text='Record Loan')
        self.create_loan_record_form(loan_frame)
        
        # Tab 3: Loan History
        history_frame = ttk.Frame(notebook)
        notebook.add(history_frame, text='Loan History')
        self.create_loan_history(history_frame)
    
    def create_emi_calculator(self, parent):
        """Create EMI calculator interface"""
        calc_container = tk.Frame(parent, bg='white')
        calc_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Input frame
        input_frame = tk.Frame(calc_container, bg='white')
        input_frame.pack(pady=20)
        
        tk.Label(input_frame, text="Car Price ($):", font=('Arial', 11), bg='white', width=20, anchor='w').grid(row=0, column=0, pady=10, padx=5)
        car_price_entry = tk.Entry(input_frame, font=('Arial', 11), width=25)
        car_price_entry.grid(row=0, column=1, pady=10, padx=5)
        
        tk.Label(input_frame, text="Down Payment ($):", font=('Arial', 11), bg='white', width=20, anchor='w').grid(row=1, column=0, pady=10, padx=5)
        down_payment_entry = tk.Entry(input_frame, font=('Arial', 11), width=25)
        down_payment_entry.grid(row=1, column=1, pady=10, padx=5)
        
        tk.Label(input_frame, text="Interest Rate (% p.a.):", font=('Arial', 11), bg='white', width=20, anchor='w').grid(row=2, column=0, pady=10, padx=5)
        rate_entry = tk.Entry(input_frame, font=('Arial', 11), width=25)
        rate_entry.insert(0, "8.5")
        rate_entry.grid(row=2, column=1, pady=10, padx=5)
        
        tk.Label(input_frame, text="Tenure (months):", font=('Arial', 11), bg='white', width=20, anchor='w').grid(row=3, column=0, pady=10, padx=5)
        tenure_entry = tk.Entry(input_frame, font=('Arial', 11), width=25)
        tenure_entry.insert(0, "60")
        tenure_entry.grid(row=3, column=1, pady=10, padx=5)
        
        # Calculate button
        button_frame = tk.Frame(calc_container, bg='white')
        button_frame.pack(pady=10)
        tk.Button(button_frame, text="Calculate EMI", font=('Arial', 12, 'bold'),
                 bg='#3498db', fg='white', cursor='hand2', command=lambda: calculate_loan(),
                 padx=40, pady=12).pack()
        
        # Result frame
        result_frame = tk.Frame(calc_container, bg='#e8f4f8', relief='ridge', bd=2)
        result_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(10, 20))
        
        tk.Label(result_frame, text="Loan Details", font=('Arial', 14, 'bold'), bg='#e8f4f8').pack(pady=15)
        
        result_text = tk.Text(result_frame, font=('Arial', 11), height=12, bg='#e8f4f8', relief='flat')
        result_text.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)
        result_text.config(state='disabled')
        
        def calculate_loan():
            try:
                car_price = float(car_price_entry.get())
                down_payment = float(down_payment_entry.get())
                rate = float(rate_entry.get())
                tenure = int(tenure_entry.get())
                
                loan_details, message = self.loan_manager.calculate_loan_for_car(
                    car_price, down_payment, rate, tenure
                )
                
                if loan_details:
                    result_text.config(state='normal')
                    result_text.delete(1.0, tk.END)
                    result_text.insert(tk.END, f"\n{'='*60}\n")
                    result_text.insert(tk.END, f"  Car Price:                 ${loan_details['car_price']:,.2f}\n")
                    result_text.insert(tk.END, f"  Down Payment:              ${loan_details['down_payment']:,.2f}\n")
                    result_text.insert(tk.END, f"{'='*60}\n")
                    result_text.insert(tk.END, f"  Loan Amount (Principal):   ${loan_details['principal']:,.2f}\n")
                    result_text.insert(tk.END, f"  Interest Rate:             {loan_details['rate']}% per annum\n")
                    result_text.insert(tk.END, f"  Loan Tenure:               {loan_details['tenure']} months\n")
                    result_text.insert(tk.END, f"{'='*60}\n")
                    result_text.insert(tk.END, f"  Monthly EMI:               ${loan_details['emi']:,.2f}\n", 'highlight')
                    result_text.insert(tk.END, f"{'='*60}\n")
                    result_text.insert(tk.END, f"  Total Interest:            ${loan_details['total_interest']:,.2f}\n")
                    result_text.insert(tk.END, f"  Total Amount Payable:      ${loan_details['total_amount']:,.2f}\n")
                    result_text.insert(tk.END, f"{'='*60}\n")
                    
                    result_text.tag_config('highlight', font=('Arial', 12, 'bold'), foreground='#0066cc')
                    result_text.config(state='disabled')
                else:
                    messagebox.showerror("Error", message)
                    
            except ValueError:
                messagebox.showerror("Error", "Please enter valid numbers!")
        
    def create_loan_record_form(self, parent):
        """Create loan record form"""
        form_container = tk.Frame(parent, bg='white')
        form_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        tk.Label(form_container, text="Record New Loan", font=('Arial', 16, 'bold'), bg='white').pack(pady=20)
        
        # Form
        form_frame = tk.Frame(form_container, bg='white')
        form_frame.pack(pady=20)
        
        tk.Label(form_frame, text="Customer Phone:", font=('Arial', 11), bg='white', width=20, anchor='w').grid(row=0, column=0, pady=10, padx=5)
        phone_entry = tk.Entry(form_frame, font=('Arial', 11), width=25)
        phone_entry.grid(row=0, column=1, pady=10, padx=5)
        
        tk.Label(form_frame, text="Car ID:", font=('Arial', 11), bg='white', width=20, anchor='w').grid(row=1, column=0, pady=10, padx=5)
        car_id_entry = tk.Entry(form_frame, font=('Arial', 11), width=25)
        car_id_entry.grid(row=1, column=1, pady=10, padx=5)
        
        tk.Label(form_frame, text="Loan Amount ($):", font=('Arial', 11), bg='white', width=20, anchor='w').grid(row=2, column=0, pady=10, padx=5)
        loan_amount_entry = tk.Entry(form_frame, font=('Arial', 11), width=25)
        loan_amount_entry.grid(row=2, column=1, pady=10, padx=5)
        
        tk.Label(form_frame, text="Interest Rate (% p.a.):", font=('Arial', 11), bg='white', width=20, anchor='w').grid(row=3, column=0, pady=10, padx=5)
        rate_entry = tk.Entry(form_frame, font=('Arial', 11), width=25)
        rate_entry.insert(0, "8.5")
        rate_entry.grid(row=3, column=1, pady=10, padx=5)
        
        tk.Label(form_frame, text="Tenure (months):", font=('Arial', 11), bg='white', width=20, anchor='w').grid(row=4, column=0, pady=10, padx=5)
        tenure_entry = tk.Entry(form_frame, font=('Arial', 11), width=25)
        tenure_entry.insert(0, "60")
        tenure_entry.grid(row=4, column=1, pady=10, padx=5)
        
        tk.Label(form_frame, text="Down Payment ($):", font=('Arial', 11), bg='white', width=20, anchor='w').grid(row=5, column=0, pady=10, padx=5)
        down_payment_entry = tk.Entry(form_frame, font=('Arial', 11), width=25)
        down_payment_entry.grid(row=5, column=1, pady=10, padx=5)
        
        def record_loan():
            try:
                phone = phone_entry.get().strip()
                car_id = int(car_id_entry.get())
                loan_amount = float(loan_amount_entry.get())
                rate = float(rate_entry.get())
                tenure = int(tenure_entry.get())
                down_payment = float(down_payment_entry.get())
                
                # Calculate EMI
                emi_details = self.loan_manager.calculate_emi(loan_amount, rate, tenure)
                if not emi_details:
                    messagebox.showerror("Error", "Invalid loan parameters!")
                    return
                
                # Get customer ID
                customer = self.db.search_customer_by_phone(phone)
                if not customer:
                    messagebox.showerror("Error", "Customer not found! Please register first.")
                    return
                
                customer_id = customer[0]
                
                # Record loan
                success, message = self.loan_manager.record_loan(
                    customer_id, car_id, loan_amount, rate, tenure,
                    emi_details['emi'], down_payment
                )
                
                if success:
                    messagebox.showinfo("Success", 
                        f"{message}\n\n"
                        f"Monthly EMI: ${emi_details['emi']:,.2f}\n"
                        f"Total Payable: ${emi_details['total_amount']:,.2f}")
                    # Clear form
                    phone_entry.delete(0, tk.END)
                    car_id_entry.delete(0, tk.END)
                    loan_amount_entry.delete(0, tk.END)
                    down_payment_entry.delete(0, tk.END)
                    rate_entry.delete(0, tk.END)
                    rate_entry.insert(0, "8.5")
                    tenure_entry.delete(0, tk.END)
                    tenure_entry.insert(0, "60")
                else:
                    messagebox.showerror("Error", message)
                    
            except ValueError:
                messagebox.showerror("Error", "Please enter valid values!")
            except Exception as e:
                messagebox.showerror("Error", f"Error: {str(e)}")
        
        # Record button
        tk.Button(form_container, text="Record Loan", font=('Arial', 12, 'bold'),
                 bg='#27ae60', fg='white', cursor='hand2', command=record_loan,
                 padx=30, pady=10).pack(pady=20)
    
    def create_loan_history(self, parent):
        """Display loan history"""
        history_container = tk.Frame(parent, bg='white')
        history_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Summary
        summary = self.loan_manager.get_loan_summary()
        summary_frame = tk.Frame(history_container, bg='#f8f9fa', relief='ridge', bd=2)
        summary_frame.pack(fill=tk.X, pady=10)
        
        tk.Label(summary_frame, text="Loan Summary", font=('Arial', 14, 'bold'), bg='#f8f9fa').pack(pady=10)
        
        stats_frame = tk.Frame(summary_frame, bg='#f8f9fa')
        stats_frame.pack(pady=10)
        
        stats = [
            ("Total Loans", summary['total_loans']),
            ("Total Loan Amount", f"${summary['total_loan_amount']:,.2f}"),
            ("Total Interest", f"${summary['total_interest']:,.2f}"),
            ("Avg Tenure", f"{summary['average_tenure']} months")
        ]
        
        for i, (label, value) in enumerate(stats):
            col = i % 2
            row = i // 2
            stat_card = tk.Frame(stats_frame, bg='white', relief='raised', bd=1)
            stat_card.grid(row=row, column=col, padx=10, pady=5, sticky='ew')
            tk.Label(stat_card, text=label, font=('Arial', 10), bg='white', fg='#666').pack(pady=5)
            tk.Label(stat_card, text=str(value), font=('Arial', 13, 'bold'), bg='white').pack(pady=5)
        
        # Loan list
        tk.Label(history_container, text="All Loans", font=('Arial', 12, 'bold'), bg='white').pack(pady=10)
        
        # Treeview for loans
        columns = ('ID', 'Customer', 'Car', 'Amount', 'Tenure', 'EMI', 'Rate', 'Date', 'Status')
        tree = ttk.Treeview(history_container, columns=columns, show='headings', height=15)
        
        for col in columns:
            tree.heading(col, text=col)
            if col == 'ID':
                tree.column(col, width=50)
            elif col in ['Amount', 'EMI']:
                tree.column(col, width=100)
            elif col in ['Tenure', 'Rate']:
                tree.column(col, width=80)
            else:
                tree.column(col, width=120)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(history_container, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        tree.pack(fill=tk.BOTH, expand=True)
        
        # Load data
        loans = self.loan_manager.get_all_loans()
        for loan in loans:
            tree.insert('', tk.END, values=(
                loan[0],  # loan_id
                loan[1],  # customer name
                f"{loan[2]} {loan[3]}",  # car brand + model
                f"${loan[4]:,.2f}",  # loan_amount
                f"{loan[5]} months",  # tenure
                f"${loan[6]:,.2f}",  # emi
                f"{loan[7]}%",  # rate
                loan[8],  # date
                loan[9]   # status
            ))
        
        # Refresh button
        tk.Button(history_container, text="Refresh", font=('Arial', 10),
                 bg='#3498db', fg='white', cursor='hand2',
                 command=lambda: self.show_loan_calculator(),
                 padx=20, pady=5).pack(pady=10)
    
    def show_reports(self):
        """Display reports"""
        self.clear_content()
        
        title = ttk.Label(self.content_area, text="Reports & Analytics", style='Title.TLabel')
        title.pack(pady=20)
        
        # Sales Report Card
        report_frame = tk.Frame(self.content_area, bg='white', relief='ridge', bd=2)
        report_frame.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Label(report_frame, text="Sales Summary", font=('Arial', 16, 'bold'), bg='white').pack(pady=10)
        
        # Get data
        sales_data = self.db.get_sales_report()
        total_sales = sales_data[0] if sales_data[0] else 0
        total_revenue = sales_data[1] if sales_data[1] else 0
        avg_sale = total_revenue / total_sales if total_sales > 0 else 0
        
        stats_text = f"""
        Total Sales: {total_sales}
        Total Revenue: ${total_revenue:,.2f}
        Average Sale Price: ${avg_sale:,.2f}
        """
        
        tk.Label(report_frame, text=stats_text, font=('Arial', 12), bg='white', justify=tk.LEFT).pack(pady=10)
        
        # Inventory Report
        inventory_frame = tk.Frame(self.content_area, bg='white', relief='ridge', bd=2)
        inventory_frame.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Label(inventory_frame, text="Inventory Summary", font=('Arial', 16, 'bold'), bg='white').pack(pady=10)
        
        cars = self.db.get_all_cars()
        total_cars = len(cars)
        available_cars = len([c for c in cars if c[7] == 'Available'])
        sold_cars = len([c for c in cars if c[7] == 'Sold'])
        
        inventory_text = f"""
        Total Cars: {total_cars}
        Available: {available_cars}
        Sold: {sold_cars}
        """
        
        tk.Label(inventory_frame, text=inventory_text, font=('Arial', 12), bg='white', justify=tk.LEFT).pack(pady=10)
        
        # Customer Report
        customer_frame = tk.Frame(self.content_area, bg='white', relief='ridge', bd=2)
        customer_frame.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Label(customer_frame, text="Customer Summary", font=('Arial', 16, 'bold'), bg='white').pack(pady=10)
        
        customers = self.db.get_all_customers()
        total_customers = len(customers)
        
        customer_text = f"""
        Total Registered Customers: {total_customers}
        """
        
        tk.Label(customer_frame, text=customer_text, font=('Arial', 12), bg='white', justify=tk.LEFT).pack(pady=10)


def main():
    """Main entry point"""
    root = tk.Tk()
    app = ShowroomGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
