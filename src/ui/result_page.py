from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

class ResultPage(QWidget):
    def __init__(self, restart_callback):
        super().__init__()
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)
        self.restart_callback = restart_callback

    def display_results(self, result_text, save_status):
        for i in reversed(range(self.layout.count())): 
            widget = self.layout.itemAt(i).widget()
            if widget: widget.setParent(None)

        title_lbl = QLabel("Результати тестування")
        title_lbl.setFont(QFont("Consolas", 14, QFont.Weight.Bold))
        self.layout.addWidget(title_lbl, alignment=Qt.AlignmentFlag.AlignCenter)

        res_lbl = QLabel(result_text)
        res_lbl.setFont(QFont("Consolas", 12))
        res_lbl.setWordWrap(True)
        res_lbl.setContentsMargins(20, 10, 20, 10)
        self.layout.addWidget(res_lbl, alignment=Qt.AlignmentFlag.AlignCenter)

        if save_status == 2:
            info_text = "Результат додано до вашої історії спроб."
        elif save_status == 1:
            info_text = "Новий результат створено."
        else:
            info_text = "Помилка при збереженні файлу!"
            
        info_lbl = QLabel(info_text)
        self.layout.addWidget(info_lbl, alignment=Qt.AlignmentFlag.AlignCenter)

        btn_restart = QPushButton("Повернутися на головну")
        btn_restart.setMinimumHeight(40)
        btn_restart.clicked.connect(self.restart_callback)
        self.layout.addWidget(btn_restart)
