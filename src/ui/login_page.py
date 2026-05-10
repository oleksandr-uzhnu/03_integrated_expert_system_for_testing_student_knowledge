from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

class LoginPage(QWidget):
    def __init__(self, start_callback):
        super().__init__()
        self.start_callback = start_callback

        layout = QVBoxLayout()
        
        title_font = QFont("Arial", 16, QFont.Weight.Bold)
        title_lbl = QLabel("Експертна система тестування")
        title_lbl.setFont(title_font)
        layout.addWidget(title_lbl, alignment=Qt.AlignmentFlag.AlignCenter)

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Введіть ваше Прізвище та Ім'я...")
        self.name_input.setMinimumHeight(40)
        layout.addWidget(self.name_input)
        
        self.btn_start = QPushButton("Почати тестування")
        self.btn_start.setMinimumHeight(50)
        self.btn_start.clicked.connect(self._validate_and_start)
        layout.addWidget(self.btn_start)
        
        self.setLayout(layout)

    def _validate_and_start(self):
        name = self.name_input.text().strip()
        
        if not name:
            QMessageBox.warning(self, "Помилка вводу", "Будь ласка, введіть ваше Прізвище та Ім'я.")
            return
            
        if len(name.split()) < 2:
            QMessageBox.warning(self, "Помилка вводу", "Введіть повне Прізвище та Ім'я (два слова).")
            return

        if any(char.isdigit() for char in name):
            QMessageBox.warning(self, "Помилка вводу", "Ім'я не може містити цифри.")
            return

        self.start_callback(name)