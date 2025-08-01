from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QLineEdit,
    QPushButton, QMessageBox, QHBoxLayout
)
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtCore import Qt
from database.db_manager import open_connection, close_connection
import bcrypt

from PyQt5.QtWidgets import QDialog, QFormLayout



class LoginWindow(QWidget):
    def __init__(self, login_callback):
        super().__init__()
        self.setWindowTitle("Prescription Medical Store Login")
        self.setGeometry(300, 300, 400, 300)
        self.setStyleSheet("""
            QWidget {
                background-color: #f9f9f9;
            }
            QLineEdit {
                padding: 8px;
                border: 1px solid #ccc;
                border-radius: 5px;
                font-size: 14px;
            }
            QPushButton {
                background-color: #0078d7;
                color: white;
                padding: 10px;
                font-weight: bold;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #005fa3;
            }
        """)

        layout = QVBoxLayout()
        layout.setSpacing(15)

        # Header
        title = QLabel("Login to Your Store")
        title.setFont(QFont("Arial", 18, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        # Username Field with Icon
        user_layout = QHBoxLayout()
        user_icon = QLabel()
        user_icon.setPixmap(QPixmap("assets/users.png").scaled(24, 24, Qt.KeepAspectRatio))
        self.user_input = QLineEdit()
        self.user_input.setPlaceholderText("Enter username")
        self.user_input.returnPressed.connect(self.login)
        user_layout.addWidget(user_icon)
        user_layout.addWidget(self.user_input)
        layout.addLayout(user_layout)

        # Password Field with Icon
        pass_layout = QHBoxLayout()
        pass_icon = QLabel()
        pass_icon.setPixmap(QPixmap("assets/password.png").scaled(24, 24, Qt.KeepAspectRatio))
        self.pass_input = QLineEdit()
        self.pass_input.setPlaceholderText("Enter password")
        self.pass_input.setEchoMode(QLineEdit.Password)
             
        self.pass_input.returnPressed.connect(self.login)
        pass_layout.addWidget(pass_icon)
        pass_layout.addWidget(self.pass_input)
        layout.addLayout(pass_layout)

        # Login Button
        self.login_button = QPushButton("Login")
        self.login_button.clicked.connect(self.login)
        layout.addWidget(self.login_button)

        self.setLayout(layout)
        self.login_callback = login_callback
        self.new_user_button = QPushButton("Create New User")
        self.new_user_button.clicked.connect(self.show_create_user_dialog)
        layout.addWidget(self.new_user_button)

    def login(self):
        username = self.user_input.text()
        password = self.pass_input.text()
        try:
            conn = open_connection()
            cursor = conn.cursor()

            query = "SELECT * FROM users WHERE userName = %s AND userPassword = %s"
            cursor.execute(query, (username, password))
            result = cursor.fetchone()
            print("Result", result)


            if result and bcrypt.checkpw(password.encode('utf-8'), result[2].encode('utf-8')):
                msg = QMessageBox(self)
                msg.setIcon(QMessageBox.Information)
                msg.setWindowTitle("✅ Login Successful")
                msg.setText("<b>Welcome to Prescription Medical Store!</b><br><br>"
                            f"<span style='color:green;'>Hello, <b>{username}</b> 👋</span><br>"
                            "Access to your dashboard has been granted.")
                msg.setStyleSheet("""
                    QMessageBox {
                        background-color: #e8f5e9;
                        font-size: 14px;
                    }
                    QPushButton {
                        background-color: #388e3c;
                        color: white;
                        border-radius: 5px;
                        padding: 5px 15px;
                    }
                    QPushButton:hover {
                        background-color: #2e7d32;
                    }
                """)
                msg.exec_()

                if self.login_callback:
                    self.login_callback(username)
                self.close()
            else:
                msg = QMessageBox(self)
                msg.setIcon(QMessageBox.Warning)
                msg.setWindowTitle("❌ Login Failed")
                msg.setText("<b style='color:red;'>Invalid username or password!</b><br><br>"
                            "Please try again or contact your administrator.")
                msg.setStyleSheet("""
                    QMessageBox {
                        background-color: #fff3e0;
                        font-size: 14px;
                    }
                    QPushButton {
                        background-color: #f4511e;
                        color: white;
                        border-radius: 5px;
                        padding: 5px 15px;
                    }
                    QPushButton:hover {
                        background-color: #e64a19;
                    }
                """)
                msg.exec_()

            cursor.close()
            close_connection(conn)

        except Exception as e:
            error_box = QMessageBox(self)
            error_box.setIcon(QMessageBox.Critical)
            error_box.setWindowTitle("⚠️ Error")
            error_box.setText("<b>Something went wrong during login!</b><br><br>"
                            f"<span style='color:red;'>{str(e)}</span>")
            error_box.setStyleSheet("""
                QMessageBox {
                    background-color: #ffebee;
                    font-size: 14px;
                }
                QPushButton {
                    background-color: #c62828;
                    color: white;
                    border-radius: 5px;
                    padding: 5px 15px;
                }
                QPushButton:hover {
                    background-color: #b71c1c;
                }
            """)
            error_box.exec_()
    def show_create_user_dialog(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("Create New User")
        dialog.setFixedSize(300, 200)

        layout = QFormLayout()

        username_input = QLineEdit()
        password_input = QLineEdit()
        password_input.setEchoMode(QLineEdit.Password)
        layout.addRow("Username:", username_input)
        layout.addRow("Password:", password_input)

        create_button = QPushButton("Create")
        layout.addWidget(create_button)

        dialog.setLayout(layout)

        def create_user():
            username = username_input.text()
            password = password_input.text()

            if not username or not password:
                QMessageBox.warning(self, "Input Error", "Please enter both username and password.")
                return

            hashed_pw = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

            try:
                conn = open_connection()
                cursor = conn.cursor()
                cursor.execute("INSERT INTO users (userName, userPassword) VALUES (%s, %s)", (username, hashed_pw))
                conn.commit()
                cursor.close()
                close_connection(conn)
                QMessageBox.information(self, "Success", f"User '{username}' created successfully.")
                dialog.accept()
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to create user:\n{str(e)}")

        create_button.clicked.connect(create_user)
        dialog.exec_()


