# modules/purchases.py

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QComboBox,
    QPushButton, QTableWidget, QTableWidgetItem, QMessageBox, QDateEdit, QCompleter, QFileDialog
)
from PyQt5.QtCore import QDate, Qt
from database.db_manager import get_connection, close_connection
import csv
import os

class PurchaseModule(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Purchase Management")
        self.resize(1000, 600)
        self.init_ui()
        self.load_vendors()
        self.load_product_names()
        self.load_purchases()

    def init_ui(self):
        layout = QVBoxLayout()

        # --- Form Layout ---
        form_layout = QHBoxLayout()

        self.vendor_combo = QComboBox()
        self.product_input = QLineEdit()
        self.quantity_input = QLineEdit()
        self.price_input = QLineEdit()
        self.expiry_input = QDateEdit()
        self.expiry_input.setDate(QDate.currentDate())
        self.date_input = QDateEdit()
        self.date_input.setDate(QDate.currentDate())

        form_layout.addWidget(QLabel("Vendor:"))
        form_layout.addWidget(self.vendor_combo)
        form_layout.addWidget(QLabel("Product:"))
        form_layout.addWidget(self.product_input)
        form_layout.addWidget(QLabel("Qty:"))
        form_layout.addWidget(self.quantity_input)
        form_layout.addWidget(QLabel("Price:"))
        form_layout.addWidget(self.price_input)
        form_layout.addWidget(QLabel("Expiry:"))
        form_layout.addWidget(self.expiry_input)
        form_layout.addWidget(QLabel("Date:"))
        form_layout.addWidget(self.date_input)

        layout.addLayout(form_layout)

        # --- Buttons ---
        btn_layout = QHBoxLayout()
        self.add_btn = QPushButton("Add")
        self.update_btn = QPushButton("Update")
        self.delete_btn = QPushButton("Delete")
        self.clear_btn = QPushButton("Clear")
        self.export_btn = QPushButton("Export to Excel")
        self.invoice_btn = QPushButton("Print Invoice")

        self.add_btn.clicked.connect(self.add_purchase)
        self.update_btn.clicked.connect(self.update_purchase)
        self.delete_btn.clicked.connect(self.delete_purchase)
        self.clear_btn.clicked.connect(self.clear_form)
        self.export_btn.clicked.connect(self.export_to_excel)
        self.invoice_btn.clicked.connect(self.print_invoice)

        btn_layout.addWidget(self.add_btn)
        btn_layout.addWidget(self.update_btn)
        btn_layout.addWidget(self.delete_btn)
        btn_layout.addWidget(self.clear_btn)
        btn_layout.addWidget(self.export_btn)
        btn_layout.addWidget(self.invoice_btn)

        layout.addLayout(btn_layout)

        # --- Table ---
        self.purchase_table = QTableWidget()
        self.purchase_table.setColumnCount(8)
        self.purchase_table.setHorizontalHeaderLabels(
            ["ID", "Vendor", "Product", "Qty", "Price", "Total", "Expiry", "Date"]
        )
        self.purchase_table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.purchase_table.cellClicked.connect(self.fill_form_from_table)

        layout.addWidget(self.purchase_table)
        self.setLayout(layout)

    def load_vendors(self):
        self.vendor_combo.clear()
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("CREATE TABLE IF NOT EXISTS vendors (id INT AUTO_INCREMENT PRIMARY KEY, name TEXT, contact TEXT, address TEXT)")
        cursor.execute("SELECT id, name FROM vendors")
        self.vendor_map = {}
        for vendor_id, name in cursor.fetchall():
            self.vendor_combo.addItem(name, vendor_id)
            self.vendor_map[name] = vendor_id
        close_connection(conn, cursor)

    def load_product_names(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("CREATE TABLE IF NOT EXISTS purchases (id INT AUTO_INCREMENT PRIMARY KEY, vendor_id INT, product TEXT, quantity INT, price FLOAT, total FLOAT, expiry_date DATE, purchase_date DATE)")
        cursor.execute("SELECT DISTINCT product FROM purchases")
        products = [row[0] for row in cursor.fetchall()]
        completer = QCompleter(products)
        completer.setCaseSensitivity(Qt.CaseInsensitive)
        self.product_input.setCompleter(completer)
        close_connection(conn, cursor)

    def load_purchases(self):
        self.purchase_table.setRowCount(0)
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT p.id, v.name, p.product, p.quantity, p.price, p.total, p.expiry_date, p.purchase_date
            FROM purchases p
            JOIN vendors v ON p.vendor_id = v.id
        ''')
        for row_num, row_data in enumerate(cursor.fetchall()):
            self.purchase_table.insertRow(row_num)
            for col_num, col_data in enumerate(row_data):
                self.purchase_table.setItem(row_num, col_num, QTableWidgetItem(str(col_data)))
        close_connection(conn, cursor)

    def add_purchase(self):
        vendor_id = self.vendor_combo.currentData()
        product = self.product_input.text()
        try:
            quantity = int(self.quantity_input.text())
            price = float(self.price_input.text())
        except ValueError:
            QMessageBox.warning(self, "Invalid Input", "Quantity and price must be numbers.")
            return
        total = quantity * price
        expiry = self.expiry_input.date().toString("yyyy-MM-dd")
        date = self.date_input.date().toString("yyyy-MM-dd")

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO purchases (vendor_id, product, quantity, price, total, expiry_date, purchase_date)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        ''', (vendor_id, product, quantity, price, total, expiry, date))
        conn.commit()
        close_connection(conn, cursor)
        self.load_purchases()
        self.load_product_names()
        self.clear_form()
        QMessageBox.information(self, "Success", "Purchase added successfully.")

    def update_purchase(self):
        row = self.purchase_table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Select Row", "Please select a row to update.")
            return

        purchase_id = self.purchase_table.item(row, 0).text()
        vendor_id = self.vendor_combo.currentData()
        product = self.product_input.text()
        try:
            quantity = int(self.quantity_input.text())
            price = float(self.price_input.text())
        except ValueError:
            QMessageBox.warning(self, "Invalid Input", "Quantity and price must be numbers.")
            return
        total = quantity * price
        expiry = self.expiry_input.date().toString("yyyy-MM-dd")
        date = self.date_input.date().toString("yyyy-MM-dd")

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE purchases SET vendor_id=%s, product=%s, quantity=%s, price=%s, total=%s, expiry_date=%s, purchase_date=%s
            WHERE id=%s
        ''', (vendor_id, product, quantity, price, total, expiry, date, purchase_id))
        conn.commit()
        close_connection(conn, cursor)
        self.load_purchases()
        QMessageBox.information(self, "Updated", "Purchase record updated.")

    def delete_purchase(self):
        row = self.purchase_table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Select Row", "Please select a row to delete.")
            return
        purchase_id = self.purchase_table.item(row, 0).text()

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM purchases WHERE id = %s", (purchase_id,))
        conn.commit()
        close_connection(conn, cursor)
        self.load_purchases()
        self.clear_form()
        QMessageBox.information(self, "Deleted", "Purchase record deleted.")

    def export_to_excel(self):
        path, _ = QFileDialog.getSaveFileName(self, "Save File", "", "CSV Files (*.csv)")
        if path:
            with open(path, mode='w', newline='') as file:
                writer = csv.writer(file)
                headers = [self.purchase_table.horizontalHeaderItem(i).text() for i in range(self.purchase_table.columnCount())]
                writer.writerow(headers)
                for row in range(self.purchase_table.rowCount()):
                    data = [self.purchase_table.item(row, col).text() for col in range(self.purchase_table.columnCount())]
                    writer.writerow(data)
            QMessageBox.information(self, "Exported", f"Data exported to {os.path.basename(path)}")

    def print_invoice(self):
        row = self.purchase_table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Select Row", "Select a purchase to print.")
            return
        data = [self.purchase_table.item(row, i).text() for i in range(self.purchase_table.columnCount())]
        invoice = (
            f"Purchase Invoice\n"
            f"------------------------\n"
            f"Vendor: {data[1]}\n"
            f"Product: {data[2]}\n"
            f"Quantity: {data[3]}\n"
            f"Price: {data[4]}\n"
            f"Total: {data[5]}\n"
            f"Expiry Date: {data[6]}\n"
            f"Purchase Date: {data[7]}"
        )
        QMessageBox.information(self, "Invoice", invoice)

    def fill_form_from_table(self, row, _):
        self.vendor_combo.setCurrentText(self.purchase_table.item(row, 1).text())
        self.product_input.setText(self.purchase_table.item(row, 2).text())
        self.quantity_input.setText(self.purchase_table.item(row, 3).text())
        self.price_input.setText(self.purchase_table.item(row, 4).text())
        self.expiry_input.setDate(QDate.fromString(self.purchase_table.item(row, 6).text(), "yyyy-MM-dd"))
        self.date_input.setDate(QDate.fromString(self.purchase_table.item(row, 7).text(), "yyyy-MM-dd"))

    def clear_form(self):
        self.product_input.clear()
        self.quantity_input.clear()
        self.price_input.clear()
        self.vendor_combo.setCurrentIndex(0)
        self.expiry_input.setDate(QDate.currentDate())
        self.date_input.setDate(QDate.currentDate())
        self.purchase_table.clearSelection()
