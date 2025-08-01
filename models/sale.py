# # from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout, QPushButton, QTableWidget, QTableWidgetItem, QHBoxLayout
# # from PyQt5.QtCore import Qt

# # class SalesModule(QWidget):
# #     def __init__(self):
# #         super().__init__()
# #         self.setWindowTitle("Sales Management")
# #         self.setMinimumSize(500, 400)
# #         self.setup_ui()

# #     def setup_ui(self):
# #         layout = QVBoxLayout()
# #         header = QLabel("Sales Records")
# #         header.setAlignment(Qt.AlignCenter)
# #         header.setStyleSheet("font-size: 16pt; font-weight: bold")
# #         self.table = QTableWidget(0, 4)
# #         self.table.setHorizontalHeaderLabels(["Invoice #", "Customer", "Total", "Date"])
# #         btn_layout = QHBoxLayout()
# #         add_btn = QPushButton("Add Sale")
# #         refresh_btn = QPushButton("Refresh")
# #         add_btn.clicked.connect(self.add_sale)
# #         refresh_btn.clicked.connect(self.load_sales)
# #         btn_layout.addWidget(add_btn)
# #         btn_layout.addWidget(refresh_btn)
# #         layout.addWidget(header)
# #         layout.addWidget(self.table)
# #         layout.addLayout(btn_layout)
# #         self.setLayout(layout)

# #     def add_sale(self):
# #         pass

# #     def load_sales(self):
# #         self.table.setRowCount(0)
# #         data = [("001", "Ali Pharmacy", "PKR 1,200", "2025-05-12")]
# #         for row_data in data:
# #             row_pos = self.table.rowCount()
# #             self.table.insertRow(row_pos)
# #             for col, item in enumerate(row_data):
# #                 self.table.setItem(row_pos, col, QTableWidgetItem(item))




# import csv
# from PyQt5.QtWidgets import (
#     QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
#     QComboBox, QTableWidget, QTableWidgetItem, QMessageBox, QHeaderView, QFileDialog
# )
# from PyQt5.QtGui import QFont
# from PyQt5.QtCore import Qt, QDate
# from database.db_manager import open_connection, close_connection


# class SalesModule(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("🧾 Sales Management")
#         self.setMinimumSize(900, 600)
#         self.setup_ui()
#         self.load_products()
#         self.load_sales()

#     def setup_ui(self):
#         layout = QVBoxLayout()

#         # Title
#         title = QLabel("🧾 Sales Management")
#         title.setFont(QFont("Arial", 16, QFont.Bold))
#         title.setAlignment(Qt.AlignCenter)
#         layout.addWidget(title)

#         # Form Layout
#         form_layout = QHBoxLayout()
#         self.product_dropdown = QComboBox()
#         self.product_dropdown.currentIndexChanged.connect(self.update_unit_price)

#         self.unit_price_input = QLineEdit()
#         self.unit_price_input.setPlaceholderText("Unit Price")
#         self.unit_price_input.setReadOnly(True)

#         self.quantity_input = QLineEdit()
#         self.quantity_input.setPlaceholderText("Quantity")

#         self.total_price_input = QLineEdit()
#         self.total_price_input.setPlaceholderText("Total Price")
#         self.total_price_input.setReadOnly(True)

#         calc_btn = QPushButton("🧮 Calc")
#         calc_btn.clicked.connect(self.calculate_total)

#         form_layout.addWidget(self.product_dropdown)
#         form_layout.addWidget(self.unit_price_input)
#         form_layout.addWidget(self.quantity_input)
#         form_layout.addWidget(calc_btn)
#         form_layout.addWidget(self.total_price_input)

#         layout.addLayout(form_layout)

#         # Buttons
#         button_layout = QHBoxLayout()
#         sell_btn = QPushButton("💰 Sell")
#         sell_btn.clicked.connect(self.make_sale)

#         export_btn = QPushButton("📁 Export to CSV")
#         export_btn.clicked.connect(self.export_sales)

#         button_layout.addWidget(sell_btn)
#         button_layout.addWidget(export_btn)
#         layout.addLayout(button_layout)

#         # Table
#         self.table = QTableWidget()
#         self.table.setColumnCount(6)
#         self.table.setHorizontalHeaderLabels([
#             "ID", "Product", "Quantity", "Unit Price", "Total Price", "Date"
#         ])
#         self.table.horizontalHeader().setStretchLastSection(True)
#         self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
#         self.table.setEditTriggers(QTableWidget.NoEditTriggers)

#         layout.addWidget(self.table)
#         self.setLayout(layout)

#     def load_products(self):
#         conn = open_connection()
#         cursor = conn.cursor()
#         cursor.execute("SELECT id, name, selling_price FROM products")
#         self.products = cursor.fetchall()
#         self.product_dropdown.clear()
#         for p in self.products:
#             self.product_dropdown.addItem(f"{p[1]} (Rs {p[2]})", userData=p)
#         cursor.close()
#         close_connection(conn)
#         self.update_unit_price()

#     def update_unit_price(self):
#         product = self.product_dropdown.currentData()
#         if product:
#             self.unit_price_input.setText(str(product[2]))

#     def calculate_total(self):
#         try:
#             qty = int(self.quantity_input.text())
#             unit_price = float(self.unit_price_input.text())
#             total = qty * unit_price
#             self.total_price_input.setText(f"{total:.2f}")
#         except ValueError:
#             QMessageBox.warning(self, "Input Error", "Invalid quantity or unit price.")

#     def make_sale(self):
#         try:
#             product = self.product_dropdown.currentData()
#             product_id = product[0]
#             product_name = product[1]
#             quantity = int(self.quantity_input.text())
#             unit_price = float(self.unit_price_input.text())
#             total_price = float(self.total_price_input.text())

#             # Check stock
#             conn = open_connection()
#             cursor = conn.cursor()
#             cursor.execute("SELECT quantity FROM products WHERE id = %s", (product_id,))
#             stock = cursor.fetchone()[0]

#             if quantity > stock:
#                 QMessageBox.warning(self, "Stock Error", "Not enough stock available.")
#                 return

#             # Insert into sales
#             cursor.execute("""
#                 INSERT INTO sales (product_id, product_name, quantity, unit_price, total_price)
#                 VALUES (%s, %s, %s, %s, %s)
#             """, (product_id, product_name, quantity, unit_price, total_price))

#             # Reduce product stock
#             cursor.execute("""
#                 UPDATE products SET quantity = quantity - %s WHERE id = %s
#             """, (quantity, product_id))

#             conn.commit()
#             cursor.close()
#             close_connection(conn)
#             self.load_sales()
#             self.load_products()
#             self.clear_inputs()
#             QMessageBox.information(self, "Success", "✅ Sale recorded successfully.")
#         except Exception as e:
#             QMessageBox.critical(self, "Error", f"Sale failed:\n{str(e)}")

#     def load_sales(self):
#         conn = open_connection()
#         cursor = conn.cursor()
#         cursor.execute("SELECT * FROM sales ORDER BY id DESC")
#         rows = cursor.fetchall()
#         self.table.setRowCount(0)
#         for row in rows:
#             row_pos = self.table.rowCount()
#             self.table.insertRow(row_pos)
#             for col, item in enumerate(row):
#                 self.table.setItem(row_pos, col, QTableWidgetItem(str(item)))
#         cursor.close()
#         close_connection(conn)

#     def clear_inputs(self):
#         self.quantity_input.clear()
#         self.total_price_input.clear()

#     def export_sales(self):
#         path, _ = QFileDialog.getSaveFileName(self, "Export Sales CSV", "", "CSV files (*.csv)")
#         if not path:
#             return
#         with open(path, mode='w', newline='', encoding='utf-8') as file:
#             writer = csv.writer(file)
#             writer.writerow(["ID", "Product", "Quantity", "Unit Price", "Total Price", "Date"])
#             for row in range(self.table.rowCount()):
#                 writer.writerow([
#                     self.table.item(row, col).text() for col in range(self.table.columnCount())
#                 ])
#         QMessageBox.information(self, "Exported", "📁 Sales exported successfully!")




import csv
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QTableWidget, QTableWidgetItem, QMessageBox, QHeaderView, QFileDialog
)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt, QDate
from database.db_manager import open_connection, close_connection


class SalesModule(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🧾 Sales Management")
        self.setMinimumSize(1000, 700)
        self.setup_ui()
        self.load_products()
        self.load_sales()

    def setup_ui(self):
        layout = QVBoxLayout()

        # Title
        title = QLabel("🧾 Sales Management")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        # Search bar
        search_layout = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("🔍 Search Product")
        self.search_input.textChanged.connect(self.search_product)
        search_layout.addWidget(self.search_input)
        layout.addLayout(search_layout)

        # Product Table
        self.product_table = QTableWidget()
        self.product_table.setColumnCount(4)
        self.product_table.setHorizontalHeaderLabels(["ID", "Product", "Unit Price", "Stock"])
        self.product_table.horizontalHeader().setStretchLastSection(True)
        self.product_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.product_table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.product_table.cellClicked.connect(self.select_product_from_table)
        layout.addWidget(self.product_table)

        # Form Layout
        form_layout = QHBoxLayout()
        self.unit_price_input = QLineEdit()
        self.unit_price_input.setPlaceholderText("Unit Price")
        self.unit_price_input.setReadOnly(True)

        self.quantity_input = QLineEdit()
        self.quantity_input.setPlaceholderText("Quantity")

        self.discount_input = QLineEdit()
        self.discount_input.setPlaceholderText("Discount")

        self.total_price_input = QLineEdit()
        self.total_price_input.setPlaceholderText("Total Price")
        self.total_price_input.setReadOnly(True)

        calc_btn = QPushButton("🧮 Calc")
        calc_btn.clicked.connect(self.calculate_total)

        form_layout.addWidget(self.unit_price_input)
        form_layout.addWidget(self.quantity_input)
        form_layout.addWidget(self.discount_input)
        form_layout.addWidget(calc_btn)
        form_layout.addWidget(self.total_price_input)

        layout.addLayout(form_layout)

        # Buttons
        button_layout = QHBoxLayout()
        sell_btn = QPushButton("💰 Sell")
        sell_btn.clicked.connect(self.make_sale)

        export_btn = QPushButton("📁 Export to CSV")
        export_btn.clicked.connect(self.export_sales)

        button_layout.addWidget(sell_btn)
        button_layout.addWidget(export_btn)
        layout.addLayout(button_layout)

        # Sales Table
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels([
            "ID", "Product", "Quantity", "Unit Price", "Discount", "Total Price", "Date"
        ])
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)

        layout.addWidget(self.table)
        self.setLayout(layout)

    def load_products(self):
        conn = open_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, selling_price, quantity FROM products")
        self.products = cursor.fetchall()
        cursor.close()
        close_connection(conn)
        self.search_product()

    def search_product(self):
        search_text = self.search_input.text().lower()
        self.product_table.setRowCount(0)
        for product in self.products:
            if search_text in product[1].lower():
                row_pos = self.product_table.rowCount()
                self.product_table.insertRow(row_pos)
                for col, item in enumerate(product):
                    self.product_table.setItem(row_pos, col, QTableWidgetItem(str(item)))

    def select_product_from_table(self, row, col):
        self.selected_product = {
            'id': int(self.product_table.item(row, 0).text()),
            'name': self.product_table.item(row, 1).text(),
            'price': float(self.product_table.item(row, 2).text()),
            'stock': int(self.product_table.item(row, 3).text())
        }
        self.unit_price_input.setText(str(self.selected_product['price']))

    def calculate_total(self):
        try:
            qty = int(self.quantity_input.text())
            unit_price = float(self.unit_price_input.text())
            discount = float(self.discount_input.text()) if self.discount_input.text() else 0.0
            total = (qty * unit_price) - discount
            self.total_price_input.setText(f"{total:.2f}")
        except ValueError:
            QMessageBox.warning(self, "Input Error", "Invalid input. Please check values.")

    def make_sale(self):
        try:
            if not hasattr(self, 'selected_product'):
                QMessageBox.warning(self, "Selection Error", "Please select a product first.")
                return

            product_id = self.selected_product['id']
            product_name = self.selected_product['name']
            stock = self.selected_product['stock']
            quantity = int(self.quantity_input.text())
            unit_price = float(self.unit_price_input.text())
            discount = float(self.discount_input.text()) if self.discount_input.text() else 0.0
            total_price = float(self.total_price_input.text())

            if quantity > stock:
                QMessageBox.warning(self, "Stock Error", "Not enough stock available.")
                return

            conn = open_connection()
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO sales (product_id, product_name, quantity, unit_price, discount, total_price)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (product_id, product_name, quantity, unit_price, discount, total_price))

            cursor.execute("""
                UPDATE products SET quantity = quantity - %s WHERE id = %s
            """, (quantity, product_id))

            conn.commit()
            cursor.close()
            close_connection(conn)
            self.load_sales()
            self.load_products()
            self.clear_inputs()
            QMessageBox.information(self, "Success", "✅ Sale recorded successfully.")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Sale failed:\n{str(e)}")

    def load_sales(self):
        conn = open_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, product_name, quantity, unit_price, discount, total_price, date FROM sales ORDER BY id DESC")
        rows = cursor.fetchall()
        self.table.setRowCount(0)
        for row in rows:
            row_pos = self.table.rowCount()
            self.table.insertRow(row_pos)
            for col, item in enumerate(row):
                self.table.setItem(row_pos, col, QTableWidgetItem(str(item)))
        cursor.close()
        close_connection(conn)

    def clear_inputs(self):
        self.unit_price_input.clear()
        self.quantity_input.clear()
        self.discount_input.clear()
        self.total_price_input.clear()

    def export_sales(self):
        path, _ = QFileDialog.getSaveFileName(self, "Export Sales CSV", "", "CSV files (*.csv)")
        if not path:
            return
        with open(path, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Product", "Quantity", "Unit Price", "Discount", "Total Price", "Date"])
            for row in range(self.table.rowCount()):
                writer.writerow([
                    self.table.item(row, col).text() for col in range(self.table.columnCount())
                ])
        QMessageBox.information(self, "Exported", "📁 Sales exported successfully!")
