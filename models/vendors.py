# # modules/vendors.py

# from PyQt5.QtWidgets import (
#     QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget,
#     QTableWidgetItem, QLabel, QLineEdit, QMessageBox, QGroupBox
# )
# from database.db_manager import get_connection, close_connection

# class VendorModule(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("Vendor Management")
#         self.resize(900, 500)

#         self.init_ui()
#         self.load_vendors()

#     def init_ui(self):
#         layout = QVBoxLayout()

#         # --- Vendor Form Section ---
#         form_group = QGroupBox("Vendor Details")
#         form_layout = QHBoxLayout()

#         self.name_input = QLineEdit()
#         self.contact_input = QLineEdit()
#         self.address_input = QLineEdit()

#         form_layout.addWidget(QLabel("Name:"))
#         form_layout.addWidget(self.name_input)
#         form_layout.addWidget(QLabel("Contact:"))
#         form_layout.addWidget(self.contact_input)
#         form_layout.addWidget(QLabel("Address:"))
#         form_layout.addWidget(self.address_input)

#         form_group.setLayout(form_layout)
#         layout.addWidget(form_group)

#         # --- Buttons ---
#         button_layout = QHBoxLayout()
#         self.add_btn = QPushButton("Add Vendor")
#         self.update_btn = QPushButton("Update Vendor")
#         self.delete_btn = QPushButton("Delete Vendor")
#         self.clear_btn = QPushButton("Clear")

#         self.add_btn.clicked.connect(self.add_vendor)
#         self.update_btn.clicked.connect(self.update_vendor)
#         self.delete_btn.clicked.connect(self.delete_vendor)
#         self.clear_btn.clicked.connect(self.clear_form)

#         button_layout.addWidget(self.add_btn)
#         button_layout.addWidget(self.update_btn)
#         button_layout.addWidget(self.delete_btn)
#         button_layout.addWidget(self.clear_btn)

#         layout.addLayout(button_layout)

#         # --- Vendor Table ---
#         self.vendor_table = QTableWidget()
#         self.vendor_table.setColumnCount(4)
#         self.vendor_table.setHorizontalHeaderLabels(["ID", "Name", "Contact", "Address"])
#         self.vendor_table.setEditTriggers(QTableWidget.NoEditTriggers)
#         self.vendor_table.cellClicked.connect(self.fill_form_from_table)

#         layout.addWidget(self.vendor_table)

#         self.setLayout(layout)

#     def load_vendors(self):
#         self.vendor_table.setRowCount(0)
#         conn = get_connection()
#         cursor = conn.cursor()
#         cursor.execute("CREATE TABLE IF NOT EXISTS vendors (id INTEGER PRIMARY KEY AUTO_INCREMENT, name TEXT, contact TEXT, address TEXT)")
#         cursor.execute("SELECT * FROM vendors")
#         rows = cursor.fetchall()
#         for row_num, row_data in enumerate(rows):
#             self.vendor_table.insertRow(row_num)
#             for col_num, col_data in enumerate(row_data):
#                 self.vendor_table.setItem(row_num, col_num, QTableWidgetItem(str(col_data)))
#         close_connection(conn, cursor)

#     def add_vendor(self):
#         name = self.name_input.text()
#         contact = self.contact_input.text()
#         address = self.address_input.text()
#         if not name:
#             QMessageBox.warning(self, "Input Error", "Vendor name is required.")
#             return
#         conn = get_connection()
#         cursor = conn.cursor()
#         cursor.execute("INSERT INTO vendors (name, contact, address) VALUES (%s, %s, %s)", (name, contact, address))
#         conn.commit()
#         close_connection(conn, cursor)
#         self.load_vendors()
#         self.clear_form()
#         QMessageBox.information(self, "Success", "Vendor added successfully.")

#     def update_vendor(self):
#         selected_row = self.vendor_table.currentRow()
#         if selected_row < 0:
#             QMessageBox.warning(self, "Select Row", "Select a vendor to update.")
#             return
#         vendor_id = self.vendor_table.item(selected_row, 0).text()
#         name = self.name_input.text()
#         contact = self.contact_input.text()
#         address = self.address_input.text()
#         conn = get_connection()
#         cursor = conn.cursor()
#         cursor.execute("UPDATE vendors SET name=%s, contact=%s, address=%s WHERE id=%s", (name, contact, address, vendor_id))
#         conn.commit()
#         close_connection(conn, cursor)
#         self.load_vendors()
#         QMessageBox.information(self, "Updated", "Vendor updated successfully.")

#     def delete_vendor(self):
#         selected_row = self.vendor_table.currentRow()
#         if selected_row < 0:
#             QMessageBox.warning(self, "Select Row", "Select a vendor to delete.")
#             return
#         vendor_id = self.vendor_table.item(selected_row, 0).text()
#         conn = get_connection()
#         cursor = conn.cursor()
#         cursor.execute("DELETE FROM vendors WHERE id=%s", (vendor_id,))
#         conn.commit()
#         close_connection(conn, cursor)
#         self.load_vendors()
#         self.clear_form()
#         QMessageBox.information(self, "Deleted", "Vendor deleted successfully.")

#     def fill_form_from_table(self, row, _column):
#         self.name_input.setText(self.vendor_table.item(row, 1).text())
#         self.contact_input.setText(self.vendor_table.item(row, 2).text())
#         self.address_input.setText(self.vendor_table.item(row, 3).text())

#     def clear_form(self):
#         self.name_input.clear()
#         self.contact_input.clear()
#         self.address_input.clear()
#         self.vendor_table.clearSelection()




from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget,
    QTableWidgetItem, QLabel, QLineEdit, QMessageBox, QGroupBox
)
from database.db_manager import get_connection, close_connection


class VendorModule(QWidget):
    def __init__(self, main_window=None):
        super().__init__()
        self.main_window = main_window
        self.setWindowTitle("Vendor Management")
        self.resize(900, 500)

        self.init_ui()
        self.load_vendors()

    def init_ui(self):
        layout = QVBoxLayout()

        # --- Back Button ---
        back_button = QPushButton("Back to Dashboard")
        back_button.clicked.connect(self.back_to_dashboard)
        layout.addWidget(back_button)

        # --- Vendor Form Section ---
        form_group = QGroupBox("Vendor Details")
        form_layout = QHBoxLayout()

        self.name_input = QLineEdit()
        self.contact_input = QLineEdit()
        self.address_input = QLineEdit()

        form_layout.addWidget(QLabel("Name:"))
        form_layout.addWidget(self.name_input)
        form_layout.addWidget(QLabel("Contact:"))
        form_layout.addWidget(self.contact_input)
        form_layout.addWidget(QLabel("Address:"))
        form_layout.addWidget(self.address_input)

        form_group.setLayout(form_layout)
        layout.addWidget(form_group)

        # --- Buttons ---
        button_layout = QHBoxLayout()
        self.add_btn = QPushButton("Add Vendor")
        self.update_btn = QPushButton("Update Vendor")
        self.delete_btn = QPushButton("Delete Vendor")
        self.clear_btn = QPushButton("Clear")

        self.add_btn.clicked.connect(self.add_vendor)
        self.update_btn.clicked.connect(self.update_vendor)
        self.delete_btn.clicked.connect(self.delete_vendor)
        self.clear_btn.clicked.connect(self.clear_form)

        button_layout.addWidget(self.add_btn)
        button_layout.addWidget(self.update_btn)
        button_layout.addWidget(self.delete_btn)
        button_layout.addWidget(self.clear_btn)

        layout.addLayout(button_layout)

        # --- Vendor Table ---
        self.vendor_table = QTableWidget()
        self.vendor_table.setColumnCount(4)
        self.vendor_table.setHorizontalHeaderLabels(["ID", "Name", "Contact", "Address"])
        self.vendor_table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.vendor_table.cellClicked.connect(self.fill_form_from_table)

        layout.addWidget(self.vendor_table)

        self.setLayout(layout)

    def back_to_dashboard(self):
        if self.main_window:
            self.main_window.show()
        self.close()

    def load_vendors(self):
        self.vendor_table.setRowCount(0)
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS vendors (
                id INTEGER PRIMARY KEY AUTO_INCREMENT,
                name TEXT,
                contact TEXT,
                address TEXT
            )
        """)
        cursor.execute("SELECT * FROM vendors")
        rows = cursor.fetchall()
        for row_num, row_data in enumerate(rows):
            self.vendor_table.insertRow(row_num)
            for col_num, col_data in enumerate(row_data):
                self.vendor_table.setItem(row_num, col_num, QTableWidgetItem(str(col_data)))
        close_connection(conn, cursor)

    def add_vendor(self):
        name = self.name_input.text()
        contact = self.contact_input.text()
        address = self.address_input.text()
        if not name:
            QMessageBox.warning(self, "Input Error", "Vendor name is required.")
            return
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO vendors (name, contact, address) VALUES (%s, %s, %s)", (name, contact, address))
        conn.commit()
        close_connection(conn, cursor)
        self.load_vendors()
        self.clear_form()
        QMessageBox.information(self, "Success", "Vendor added successfully.")

    def update_vendor(self):
        selected_row = self.vendor_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Select Row", "Select a vendor to update.")
            return
        vendor_id = self.vendor_table.item(selected_row, 0).text()
        name = self.name_input.text()
        contact = self.contact_input.text()
        address = self.address_input.text()
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE vendors SET name=%s, contact=%s, address=%s WHERE id=%s", (name, contact, address, vendor_id))
        conn.commit()
        close_connection(conn, cursor)
        self.load_vendors()
        QMessageBox.information(self, "Updated", "Vendor updated successfully.")

    def delete_vendor(self):
        selected_row = self.vendor_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Select Row", "Select a vendor to delete.")
            return
        vendor_id = self.vendor_table.item(selected_row, 0).text()
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM vendors WHERE id=%s", (vendor_id,))
        conn.commit()
        close_connection(conn, cursor)
        self.load_vendors()
        self.clear_form()
        QMessageBox.information(self, "Deleted", "Vendor deleted successfully.")

    def fill_form_from_table(self, row, _column):
        self.name_input.setText(self.vendor_table.item(row, 1).text())
        self.contact_input.setText(self.vendor_table.item(row, 2).text())
        self.address_input.setText(self.vendor_table.item(row, 3).text())

    def clear_form(self):
        self.name_input.clear()
        self.contact_input.clear()
        self.address_input.clear()
        self.vendor_table.clearSelection()
