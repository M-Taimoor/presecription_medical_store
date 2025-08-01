# from PyQt5.QtWidgets import (
#     QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
#     QTableWidget, QTableWidgetItem, QMessageBox, QHeaderView, QComboBox, QDateEdit
# )
# from PyQt5.QtGui import QFont
# from PyQt5.QtCore import Qt, QDate
# from database.db_manager import open_connection, close_connection


# class ProductModule(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("🧾 Product Management")
#         self.setMinimumSize(800, 500)
#         self.setup_ui()
#         self.load_products()

#     def setup_ui(self):
#         layout = QVBoxLayout()

#         # Title
#         title = QLabel("🧾 Product Management")
#         title.setFont(QFont("Arial", 16, QFont.Bold))
#         title.setAlignment(Qt.AlignCenter)
#         layout.addWidget(title)

#         # Form Layout
#         form_layout = QHBoxLayout()

#         self.name_input = QLineEdit()
#         self.name_input.setPlaceholderText("Product Name")

#         self.unit_input = QComboBox()
#         self.unit_input.addItems(["Box", "Pack", "Bottle", "Tablet", "Piece"])

#         self.purchase_price_input = QLineEdit()
#         self.purchase_price_input.setPlaceholderText("Purchase Price")

#         self.selling_price_input = QLineEdit()
#         self.selling_price_input.setPlaceholderText("Selling Price")

#         self.quantity_input = QLineEdit()
#         self.quantity_input.setPlaceholderText("Quantity")

#         self.expiry_input = QDateEdit()
#         self.expiry_input.setDisplayFormat("yyyy-MM-dd")
#         self.expiry_input.setCalendarPopup(True)
#         self.expiry_input.setDate(QDate.currentDate())

#         form_layout.addWidget(self.name_input)
#         form_layout.addWidget(self.unit_input)
#         form_layout.addWidget(self.purchase_price_input)
#         form_layout.addWidget(self.selling_price_input)
#         form_layout.addWidget(self.quantity_input)
#         form_layout.addWidget(self.expiry_input)

#         layout.addLayout(form_layout)

#         # Buttons
#         button_layout = QHBoxLayout()

#         add_btn = QPushButton("➕ Add")
#         add_btn.clicked.connect(self.add_product)
#         update_btn = QPushButton("🔄 Update")
#         update_btn.clicked.connect(self.update_product)
#         delete_btn = QPushButton("❌ Delete")
#         delete_btn.clicked.connect(self.delete_product)

#         button_layout.addWidget(add_btn)
#         button_layout.addWidget(update_btn)
#         button_layout.addWidget(delete_btn)

#         layout.addLayout(button_layout)

#         # Table
#         self.table = QTableWidget()
#         self.table.setColumnCount(7)
#         self.table.setHorizontalHeaderLabels([
#             "ID", "Name", "Unit", "Purchase Price",
#             "Selling Price", "Quantity", "Expiry"
#         ])
#         self.table.horizontalHeader().setStretchLastSection(True)
#         self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
#         self.table.setEditTriggers(QTableWidget.NoEditTriggers)
#         self.table.cellClicked.connect(self.table_item_selected)

#         layout.addWidget(self.table)
#         self.setLayout(layout)

#     def load_products(self):
#         conn = open_connection()
#         cursor = conn.cursor()
#         cursor.execute("SELECT * FROM products")
#         rows = cursor.fetchall()
#         self.table.setRowCount(0)
#         for row in rows:
#             row_pos = self.table.rowCount()
#             self.table.insertRow(row_pos)
#             for col, item in enumerate(row):
#                 self.table.setItem(row_pos, col, QTableWidgetItem(str(item)))
#         cursor.close()
#         close_connection(conn)

#     def add_product(self):
#         name = self.name_input.text()
#         unit = self.unit_input.currentText()
#         p_price = self.purchase_price_input.text()
#         s_price = self.selling_price_input.text()
#         quantity = self.quantity_input.text()
#         expiry = self.expiry_input.date().toString("yyyy-MM-dd")

#         if not name or not p_price or not s_price or not quantity:
#             QMessageBox.warning(self, "Validation", "All fields must be filled.")
#             return

#         conn = open_connection()
#         cursor = conn.cursor()
#         cursor.execute("""
#             INSERT INTO products (name, unit, purchase_price, selling_price, quantity, expiry_date)
#             VALUES (%s, %s, %s, %s, %s, %s)
#         """, (name, unit, p_price, s_price, quantity, expiry))
#         conn.commit()
#         cursor.close()
#         close_connection(conn)
#         self.load_products()
#         self.clear_inputs()
#         QMessageBox.information(self, "Success", "✅ Product added successfully!")

#     def update_product(self):
#         if not hasattr(self, 'selected_id'):
#             QMessageBox.warning(self, "Select", "Select a product to update.")
#             return

#         conn = open_connection()
#         cursor = conn.cursor()
#         cursor.execute("""
#             UPDATE products SET name=%s, unit=%s, purchase_price=%s,
#             selling_price=%s, quantity=%s, expiry_date=%s WHERE id=%s
#         """, (
#             self.name_input.text(),
#             self.unit_input.currentText(),
#             self.purchase_price_input.text(),
#             self.selling_price_input.text(),
#             self.quantity_input.text(),
#             self.expiry_input.date().toString("yyyy-MM-dd"),
#             self.selected_id
#         ))
#         conn.commit()
#         cursor.close()
#         close_connection(conn)
#         self.load_products()
#         self.clear_inputs()
#         QMessageBox.information(self, "Updated", "🔄 Product updated.")

#     def delete_product(self):
#         if not hasattr(self, 'selected_id'):
#             QMessageBox.warning(self, "Select", "Select a product to delete.")
#             return

#         reply = QMessageBox.question(self, 'Confirm Delete',
#                                      "Are you sure to delete this product?",
#                                      QMessageBox.Yes | QMessageBox.No)
#         if reply == QMessageBox.Yes:
#             conn = open_connection()
#             cursor = conn.cursor()
#             cursor.execute("DELETE FROM products WHERE id=%s", (self.selected_id,))
#             conn.commit()
#             cursor.close()
#             close_connection(conn)
#             self.load_products()
#             self.clear_inputs()
#             QMessageBox.information(self, "Deleted", "❌ Product deleted.")

#     def table_item_selected(self, row, column):
#         self.selected_id = int(self.table.item(row, 0).text())
#         self.name_input.setText(self.table.item(row, 1).text())
#         self.unit_input.setCurrentText(self.table.item(row, 2).text())
#         self.purchase_price_input.setText(self.table.item(row, 3).text())
#         self.selling_price_input.setText(self.table.item(row, 4).text())
#         self.quantity_input.setText(self.table.item(row, 5).text())
#         date_str = self.table.item(row, 6).text()
#         self.expiry_input.setDate(QDate.fromString(date_str, "yyyy-MM-dd"))

#     def clear_inputs(self):
#         self.name_input.clear()
#         self.purchase_price_input.clear()
#         self.selling_price_input.clear()
#         self.quantity_input.clear()
#         self.expiry_input.setDate(QDate.currentDate())
#         self.unit_input.setCurrentIndex(0)
#         if hasattr(self, 'selected_id'):
#             del self.selected_id




import csv
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QTableWidget, QTableWidgetItem, QMessageBox, QHeaderView, QComboBox, QDateEdit, QFileDialog
)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt, QDate
from database.db_manager import open_connection, close_connection


class ProductModule(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🧾 Product Management")
        self.setMinimumSize(900, 600)
        self.setup_ui()
        self.load_products()

    def setup_ui(self):
        layout = QVBoxLayout()

        # Title
        title = QLabel("🧾 Product Management")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        # Search Bar
        search_layout = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("🔍 Search by Product Name...")
        self.search_input.textChanged.connect(self.search_products)
        export_btn = QPushButton("📁 Export to CSV")
        export_btn.clicked.connect(self.export_to_csv)
        search_layout.addWidget(self.search_input)
        search_layout.addWidget(export_btn)
        layout.addLayout(search_layout)

        # Form Layout
        form_layout = QHBoxLayout()

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Product Name")

        self.unit_input = QComboBox()
        self.unit_input.addItems(["Box", "Pack", "Bottle", "Tablet", "Piece"])

        self.purchase_price_input = QLineEdit()
        self.purchase_price_input.setPlaceholderText("Purchase Price")

        self.selling_price_input = QLineEdit()
        self.selling_price_input.setPlaceholderText("Selling Price")

        self.quantity_input = QLineEdit()
        self.quantity_input.setPlaceholderText("Quantity")

        self.expiry_input = QDateEdit()
        self.expiry_input.setDisplayFormat("yyyy-MM-dd")
        self.expiry_input.setCalendarPopup(True)
        self.expiry_input.setMinimumDate(QDate.currentDate())  # ✅ Disallow past dates
        self.expiry_input.setDate(QDate.currentDate())

        form_layout.addWidget(self.name_input)
        form_layout.addWidget(self.unit_input)
        form_layout.addWidget(self.purchase_price_input)
        form_layout.addWidget(self.selling_price_input)
        form_layout.addWidget(self.quantity_input)
        form_layout.addWidget(self.expiry_input)

        layout.addLayout(form_layout)

        # Buttons
        button_layout = QHBoxLayout()

        add_btn = QPushButton("➕ Add")
        add_btn.clicked.connect(self.add_product)
        update_btn = QPushButton("🔄 Update")
        update_btn.clicked.connect(self.update_product)
        delete_btn = QPushButton("❌ Delete")
        delete_btn.clicked.connect(self.delete_product)

        button_layout.addWidget(add_btn)
        button_layout.addWidget(update_btn)
        button_layout.addWidget(delete_btn)

        layout.addLayout(button_layout)

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels([
            "ID", "Name", "Unit", "Purchase Price",
            "Selling Price", "Quantity", "Expiry"
        ])
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.cellClicked.connect(self.table_item_selected)

        layout.addWidget(self.table)
        self.setLayout(layout)

    def load_products(self, query="SELECT * FROM products"):
        conn = open_connection()
        cursor = conn.cursor()
        cursor.execute(query)
        rows = cursor.fetchall()
        self.table.setRowCount(0)
        for row in rows:
            row_pos = self.table.rowCount()
            self.table.insertRow(row_pos)
            for col, item in enumerate(row):
                self.table.setItem(row_pos, col, QTableWidgetItem(str(item)))
        cursor.close()
        close_connection(conn)

    def add_product(self):
        name = self.name_input.text()
        unit = self.unit_input.currentText()
        p_price = self.purchase_price_input.text()
        s_price = self.selling_price_input.text()
        quantity = self.quantity_input.text()
        expiry = self.expiry_input.date().toString("yyyy-MM-dd")

        if not name or not p_price or not s_price or not quantity:
            QMessageBox.warning(self, "Validation", "All fields must be filled.")
            return

        conn = open_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO products (name, unit, purchase_price, selling_price, quantity, expiry_date)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (name, unit, p_price, s_price, quantity, expiry))
        conn.commit()
        cursor.close()
        close_connection(conn)
        self.load_products()
        self.clear_inputs()
        QMessageBox.information(self, "Success", "✅ Product added successfully!")

    def update_product(self):
        if not hasattr(self, 'selected_id'):
            QMessageBox.warning(self, "Select", "Select a product to update.")
            return

        conn = open_connection()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE products SET name=%s, unit=%s, purchase_price=%s,
            selling_price=%s, quantity=%s, expiry_date=%s WHERE id=%s
        """, (
            self.name_input.text(),
            self.unit_input.currentText(),
            self.purchase_price_input.text(),
            self.selling_price_input.text(),
            self.quantity_input.text(),
            self.expiry_input.date().toString("yyyy-MM-dd"),
            self.selected_id
        ))
        conn.commit()
        cursor.close()
        close_connection(conn)
        self.load_products()
        self.clear_inputs()
        QMessageBox.information(self, "Updated", "🔄 Product updated.")

    def delete_product(self):
        if not hasattr(self, 'selected_id'):
            QMessageBox.warning(self, "Select", "Select a product to delete.")
            return

        reply = QMessageBox.question(self, 'Confirm Delete',
                                     "Are you sure to delete this product?",
                                     QMessageBox.Yes | QMessageBox.No)
        if reply == QMessageBox.Yes:
            conn = open_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM products WHERE id=%s", (self.selected_id,))
            conn.commit()
            cursor.close()
            close_connection(conn)
            self.load_products()
            self.clear_inputs()
            QMessageBox.information(self, "Deleted", "❌ Product deleted.")

    def table_item_selected(self, row, column):
        self.selected_id = int(self.table.item(row, 0).text())
        self.name_input.setText(self.table.item(row, 1).text())
        self.unit_input.setCurrentText(self.table.item(row, 2).text())
        self.purchase_price_input.setText(self.table.item(row, 3).text())
        self.selling_price_input.setText(self.table.item(row, 4).text())
        self.quantity_input.setText(self.table.item(row, 5).text())
        date_str = self.table.item(row, 6).text()
        self.expiry_input.setDate(QDate.fromString(date_str, "yyyy-MM-dd"))

    def clear_inputs(self):
        self.name_input.clear()
        self.purchase_price_input.clear()
        self.selling_price_input.clear()
        self.quantity_input.clear()
        self.expiry_input.setDate(QDate.currentDate())
        self.unit_input.setCurrentIndex(0)
        if hasattr(self, 'selected_id'):
            del self.selected_id

    def search_products(self):
        text = self.search_input.text().strip()
        if text:
            query = f"SELECT * FROM products WHERE name LIKE '%{text}%'"
        else:
            query = "SELECT * FROM products"
        self.load_products(query)

    def export_to_csv(self):
        path, _ = QFileDialog.getSaveFileName(self, "Save CSV", "", "CSV files (*.csv)")
        if not path:
            return
        with open(path, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Name", "Unit", "Purchase Price", "Selling Price", "Quantity", "Expiry"])
            for row in range(self.table.rowCount()):
                writer.writerow([
                    self.table.item(row, col).text() for col in range(self.table.columnCount())
                ])
        QMessageBox.information(self, "Exported", "📁 Product list exported successfully!")
