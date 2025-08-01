# # ui/main_window.py

# from PyQt5.QtWidgets import (
#     QWidget, QLabel, QVBoxLayout, QHBoxLayout, QPushButton,
#     QMessageBox, QGridLayout
# )
# from PyQt5.QtGui import QFont
# from PyQt5.QtCore import Qt
# from models.vendors import VendorModule  # Assuming you have a VendorModule class in models/vendors.py
# from models.purchase import PurchaseModule  # Assuming you have a PurchaseModule class in models/purchases.py

# class MainWindow(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("Prescription Medical Store - Dashboard")
#         self.setMinimumSize(600, 400)
#         self.setup_ui()

#     def setup_ui(self):
#         main_layout = QVBoxLayout()

#         # Header
#         header_label = QLabel("Prescription Medical Store Dashboard")
#         header_label.setFont(QFont("Arial", 18, QFont.Bold))
#         header_label.setAlignment(Qt.AlignCenter)
#         main_layout.addWidget(header_label)

#         # Grid layout for buttons
#         grid = QGridLayout()
#         grid.setSpacing(15)

#         # Define button features
#         features = [
#             ("💰 Sales Management", self.open_sales),
#             ("📦 Purchase Management", self.open_purchase),
#             ("👥 Customer Accounts", self.open_customers),
#             ("🏪 Vendor Accounts", self.open_vendors),
#             ("📄 Credit Sales", self.open_credit_sales),
#             ("💸 Daily Expenses", self.open_expenses),
#             ("📊 Profit/Loss Reports", self.open_profit_loss),
#             ("📈 Graphical Reports", self.open_graphs),
#         ]

#         # Add buttons to the grid
#         for index, (label, handler) in enumerate(features):
#             button = QPushButton(label)
#             button.setMinimumHeight(40)
#             button.setStyleSheet("font-size: 14px;")
#             button.clicked.connect(handler)
#             row = index // 2
#             col = index % 2
#             grid.addWidget(button, row, col)

#         main_layout.addLayout(grid)

#         # Logout Button
#         logout_btn = QPushButton("🚪 Logout")
#         logout_btn.setStyleSheet("background-color: #e74c3c; color: white; font-weight: bold;")
#         logout_btn.clicked.connect(self.logout)
#         main_layout.addWidget(logout_btn, alignment=Qt.AlignRight)

#         self.setLayout(main_layout)

#     # Placeholder methods for button actions
#     def open_sales(self):
#         QMessageBox.information(self, "Sales", "Open Sales Management Module")

#     def open_purchase(self):
#         QMessageBox.information(self, "Purchase", "Open Purchase Management Module")
#         self.purchase_window = PurchaseModule()
#         self.purchase_window.show()

#     def open_customers(self):
#         QMessageBox.information(self, "Customers", "Open Customer Accounts Module")

#     def open_vendors(self):
#         QMessageBox.information(self, "Vendors", "Open Vendor Accounts Module")
#         self.vendor_window = VendorModule()
#         self.vendor_window.show()

#     def open_credit_sales(self):
#         QMessageBox.information(self, "Credit Sales", "Open Credit Sales Module")

#     def open_expenses(self):
#         QMessageBox.information(self, "Expenses", "Open Daily Expenses Module")

#     def open_profit_loss(self):
#         QMessageBox.information(self, "Reports", "Open Profit and Loss Reports")

#     def open_graphs(self):
#         QMessageBox.information(self, "Graphs", "Open Graphical Reports")

#     def logout(self):
#         confirm = QMessageBox.question(
#             self, "Logout", "Are you sure you want to logout?",
#             QMessageBox.Yes | QMessageBox.No
#         )
#         if confirm == QMessageBox.Yes:
#             self.close()  # You can also redirect to login window here



# ui/main_window.py

# from PyQt5.QtWidgets import (
#     QWidget, QLabel, QVBoxLayout, QHBoxLayout, QPushButton,
#     QMessageBox, QGridLayout
# )
# from PyQt5.QtGui import QFont
# from PyQt5.QtCore import Qt, QTimer, QDateTime
# from models.vendors import VendorModule
# from models.purchase import PurchaseModule


# class MainWindow(QWidget):
#     def __init__(self, username):
#         super().__init__()
#         self.username = username.upper()
#         self.setWindowTitle("Prescription Medical Store - Dashboard")
#         self.setMinimumSize(700, 500)
#         self.setup_ui()

#     def setup_ui(self):
#         self.setStyleSheet("""
#             QWidget {
#                 background-color: #f0f8ff;
#             }
#             QPushButton {
#                 font-size: 14px;
#                 padding: 10px;
#                 border-radius: 5px;
#                 background-color: #3498db;
#                 color: white;
#             }
#             QPushButton:hover {
#                 background-color: #2980b9;
#             }
#         """)

#         main_layout = QVBoxLayout()

#         # Top bar with welcome & time
#         top_layout = QHBoxLayout()

#         welcome_label = QLabel(f"👋 Welcome, <b>{self.username}</b>")
#         welcome_label.setFont(QFont("Arial", 12))
#         welcome_label.setTextFormat(Qt.RichText)

#         self.datetime_label = QLabel()
#         self.datetime_label.setFont(QFont("Arial", 12))
#         self.update_datetime()  # Initialize

#         top_layout.addWidget(welcome_label)
#         top_layout.addStretch()
#         top_layout.addWidget(self.datetime_label)

#         # Timer to update datetime every second
#         timer = QTimer(self)
#         timer.timeout.connect(self.update_datetime)
#         timer.start(1000)

#         main_layout.addLayout(top_layout)

#         # Header
#         header_label = QLabel("Prescription Medical Store Dashboard")
#         header_label.setFont(QFont("Arial", 20, QFont.Bold))
#         header_label.setAlignment(Qt.AlignCenter)
#         main_layout.addWidget(header_label)

#         # Grid layout for buttons
#         grid = QGridLayout()
#         grid.setSpacing(15)

#         features = [
#             ("💰 Sales Management", self.open_sales),
#             ("📦 Purchase Management", self.open_purchase),
#             ("👥 Customer Accounts", self.open_customers),
#             ("🏪 Vendor Accounts", self.open_vendors),
#             ("📄 Credit Sales", self.open_credit_sales),
#             ("💸 Daily Expenses", self.open_expenses),
#             ("📊 Profit/Loss Reports", self.open_profit_loss),
#             ("📈 Graphi  cal Reports", self.open_graphs),
#         ]

#         for index, (label, handler) in enumerate(features):
#             button = QPushButton(label)
#             button.clicked.connect(handler)
#             row = index // 2
#             col = index % 2
#             grid.addWidget(button, row, col)

#         main_layout.addLayout(grid)

#         # Logout Button
#         logout_btn = QPushButton("🚪 Logout")
#         logout_btn.setStyleSheet("background-color: #e74c3c; color: white; font-weight: bold;")
#         logout_btn.clicked.connect(self.logout)
#         main_layout.addWidget(logout_btn, alignment=Qt.AlignRight)

#         self.setLayout(main_layout)

#     def update_datetime(self):
#         current_time = QDateTime.currentDateTime().toString("dddd, MMMM d, yyyy - hh:mm:ss AP")
#         self.datetime_label.setText(f"🕒 {current_time}")

#     # Module stubs
#     def open_sales(self):
#         QMessageBox.information(self, "Sales", "Open Sales Management Module")

#     def open_purchase(self):
#         self.purchase_window = PurchaseModule()
#         self.purchase_window.show()

#     def open_customers(self):
#         QMessageBox.information(self, "Customers", "Open Customer Accounts Module")

#     def open_vendors(self):
#         self.vendor_window = VendorModule()
#         self.vendor_window.show()

#     def open_credit_sales(self):
#         QMessageBox.information(self, "Credit Sales", "Open Credit Sales Module")

#     def open_expenses(self):
#         QMessageBox.information(self, "Expenses", "Open Daily Expenses Module")

#     def open_profit_loss(self):
#         QMessageBox.information(self, "Reports", "Open Profit and Loss Reports")

#     def open_graphs(self):
#         QMessageBox.information(self, "Graphs", "Open Graphical Reports")

#     def logout(self):
#         confirm = QMessageBox.question(
#             self, "Logout", "Are you sure you want to logout?",
#             QMessageBox.Yes | QMessageBox.No
#         )
#         if confirm == QMessageBox.Yes:
#             self.close()



from PyQt5.QtWidgets import (
    QWidget, QLabel, QVBoxLayout, QHBoxLayout, QPushButton,
    QMessageBox, QGridLayout
)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt, QTimer, QDateTime
from models.vendors import VendorModule
from models.purchase import PurchaseModule
from models.products import ProductModule  # ✅ Import the new Product module
from models.sale import SalesModule  # Assuming you have a SalesModule class in models/sales.py


class MainWindow(QWidget):
    def __init__(self, username):
        super().__init__()
        self.username = username.upper()
        self.setWindowTitle("Prescription Medical Store - Dashboard")
        self.setMinimumSize(700, 500)
        self.setup_ui()

    def setup_ui(self):
        self.setStyleSheet("""
            QWidget {
                background-color: #f0f8ff;
            }
            QPushButton {
                font-size: 14px;
                padding: 10px;
                border-radius: 5px;
                background-color: #3498db;
                color: white;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
        """)

        main_layout = QVBoxLayout()

        # Top bar with welcome & time
        top_layout = QHBoxLayout()

        welcome_label = QLabel(f"👋 Welcome, <b>{self.username}</b>")
        welcome_label.setFont(QFont("Arial", 12))
        welcome_label.setTextFormat(Qt.RichText)

        self.datetime_label = QLabel()
        self.datetime_label.setFont(QFont("Arial", 12))
        self.update_datetime()

        top_layout.addWidget(welcome_label)
        top_layout.addStretch()
        top_layout.addWidget(self.datetime_label)

        timer = QTimer(self)
        timer.timeout.connect(self.update_datetime)
        timer.start(1000)

        main_layout.addLayout(top_layout)

        # Header
        header_label = QLabel("Prescription Medical Store Dashboard")
        header_label.setFont(QFont("Arial", 20, QFont.Bold))
        header_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(header_label)

        # Grid layout for buttons
        grid = QGridLayout()
        grid.setSpacing(15)

        features = [
            ("🧾 Product Management", self.open_products),  # ✅ Added product management
            ("💰 Sales Management", self.open_sales),
            ("📦 Purchase Management", self.open_purchase),
            ("👥 Customer Accounts", self.open_customers),
            ("🏪 Vendor Accounts", self.open_vendors),
            ("📄 Credit Sales", self.open_credit_sales),
            ("💸 Daily Expenses", self.open_expenses),
            ("📊 Profit/Loss Reports", self.open_profit_loss),
            ("📈 Graphical Reports", self.open_graphs),
        ]

        for index, (label, handler) in enumerate(features):
            button = QPushButton(label)
            button.clicked.connect(handler)
            row = index // 2
            col = index % 2
            grid.addWidget(button, row, col)

        main_layout.addLayout(grid)

        # Logout Button
        logout_btn = QPushButton("🚪 Logout")
        logout_btn.setStyleSheet("background-color: #e74c3c; color: white; font-weight: bold;")
        logout_btn.clicked.connect(self.logout)
        main_layout.addWidget(logout_btn, alignment=Qt.AlignRight)

        self.setLayout(main_layout)

    def update_datetime(self):
        current_time = QDateTime.currentDateTime().toString("dddd, MMMM d, yyyy - hh:mm:ss AP")
        self.datetime_label.setText(f"🕒 {current_time}")

    def open_sales(self):
        QMessageBox.information(self, "Sales", "Open Sales Management Module")
        self.sales_window = SalesModule()  # Assuming you have a SalesModule class
        self.sales_window.show()
    def open_purchase(self):
        self.purchase_window = PurchaseModule()
        self.purchase_window.show()

    def open_customers(self):
        QMessageBox.information(self, "Customers", "Open Customer Accounts Module")

    def open_vendors(self):
        self.vendor_window = VendorModule()
        self.vendor_window.show()

    def open_credit_sales(self):
        QMessageBox.information(self, "Credit Sales", "Open Credit Sales Module")

    def open_expenses(self):
        QMessageBox.information(self, "Expenses", "Open Daily Expenses Module")

    def open_profit_loss(self):
        QMessageBox.information(self, "Reports", "Open Profit and Loss Reports")

    def open_graphs(self):
        QMessageBox.information(self, "Graphs", "Open Graphical Reports")

    def open_products(self):
        self.product_window = ProductModule()  # ✅ Open the Product Module window
        self.product_window.show()

    def logout(self):
        confirm = QMessageBox.question(
            self, "Logout", "Are you sure you want to logout?",
            QMessageBox.Yes | QMessageBox.No
        )
        if confirm == QMessageBox.Yes:
            self.close()
