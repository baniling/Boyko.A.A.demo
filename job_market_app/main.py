from PyQt5.QtWidgets import QApplication
from ui.login_window import LoginWindow
from models.database import initialize_database
import sys


initialize_database()

app = QApplication(sys.argv)

app.setStyleSheet("""

QWidget {
    background-color: #1e1e1e;
    color: white;
    font-size: 14px;
    font-family: Segoe UI;
}

QLineEdit {
    background-color: #2b2b2b;
    border: 1px solid #444;
    border-radius: 8px;
    padding: 8px;
    color: white;
}

QLineEdit:focus {
    border: 1px solid #00b894;
}

QComboBox {
    background-color: #2b2b2b;
    border: 1px solid #444;
    border-radius: 8px;
    padding: 6px;
    color: white;
}

QComboBox:hover {
    border: 1px solid #00b894;
}

QPushButton {
    background-color: #00b894;
    border: none;
    border-radius: 10px;
    padding: 10px;
    color: white;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #00cec9;
}

QPushButton:pressed {
    background-color: #009688;
}

QPushButton:disabled {
    background-color: #555;
    color: #999;
}

QTableWidget {
    background-color: #2b2b2b;
    border: 1px solid #444;
    gridline-color: #555;
    selection-background-color: #00b894;
    border-radius: 10px;
}

QHeaderView::section {
    background-color: #00b894;
    color: white;
    padding: 8px;
    border: none;
    font-weight: bold;
}

QTableWidget::item {
    padding: 5px;
}

QScrollBar:vertical {
    border: none;
    background: #2b2b2b;
    width: 10px;
}

QScrollBar::handle:vertical {
    background: #00b894;
    border-radius: 5px;
}

QMessageBox {
    background-color: #2b2b2b;
}

""")

window = LoginWindow()
window.show()

sys.exit(app.exec())