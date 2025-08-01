from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout, QPushButton, QTableWidget, QTableWidgetItem, QHBoxLayout
from PyQt5.QtCore import Qt


class CustomersModule(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Customer Accounts")
        self.setMinimumSize(500, 400)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()
        header = QLabel("Customer Records")
        header.setAlignment(Qt.AlignCenter)
        header.setStyleSheet("font-size: 16pt; font-weight: bold")
        self.table = QTableWidget(0, 3)
        self.table.setHorizontalHeaderLabels(["Customer ID", "Name", "Balance"])
        btn_layout = QHBoxLayout()
        add_btn = QPushButton("Add Customer")
        refresh_btn = QPushButton("Refresh")
        add_btn.clicked.connect(self.add_customer)
        refresh_btn.clicked.connect(self.load_customers)
        btn_layout.addWidget(add_btn)
        btn_layout.addWidget(refresh_btn)
        layout.addWidget(header)
        layout.addWidget(self.table)
        layout.addLayout(btn_layout)
        self.setLayout(layout)

    def add_customer(self):
        pass

    def load_customers(self):
        self.table.setRowCount(0)
        data = [("C001", "Zain Pharma", "PKR 1,000")]
        for row_data in data:
            row_pos = self.table.rowCount()
            self.table.insertRow(row_pos)
            for col, item in enumerate(row_data):
                self.table.setItem(row_pos, col, QTableWidgetItem(item))