import sys
from PyQt5.QtWidgets import QApplication
from ui.login_window import LoginWindow
from ui.main_window import MainWindow

# Modified to accept username from login
def launch_main_window(username):
    global main_win
    main_win = MainWindow(username)
    main_win.show()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    login_win = LoginWindow(login_callback=launch_main_window)
    login_win.show()
    sys.exit(app.exec_())