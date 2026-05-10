from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QRadioButton, QButtonGroup, QPushButton
from PyQt6.QtGui import QFont

class TestPage(QWidget):
    def __init__(self, next_callback):
        super().__init__()
        self.next_callback = next_callback

        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

    def render_question(self, question_data, current_idx, total_count):
        for i in reversed(range(self.layout.count())): 
            widget = self.layout.itemAt(i).widget()
            if widget: widget.setParent(None)

        self.layout.addWidget(QLabel(f"Питання {current_idx + 1} з {total_count}"))
        
        lbl_q = QLabel(question_data['question'])
        lbl_q.setFont(QFont("Arial", 12))
        lbl_q.setWordWrap(True)
        self.layout.addWidget(lbl_q)

        self.group = QButtonGroup(self)
        for opt in question_data['opts']:
            rb = QRadioButton(opt)
            self.group.addButton(rb)
            self.layout.addWidget(rb)

        btn_next = QPushButton("Підтвердити відповідь")
        btn_next.clicked.connect(self._on_submit)
        self.layout.addWidget(btn_next)

    def _on_submit(self):
        selected = self.group.checkedButton()
        if selected:
            self.next_callback(selected.text())
        else:
            from PyQt6.QtWidgets import QMessageBox
            QMessageBox.information(self, "Вибір", "Оберіть варіант!")
