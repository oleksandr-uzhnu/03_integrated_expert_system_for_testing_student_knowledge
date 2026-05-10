from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QRadioButton, QButtonGroup, QPushButton
from PyQt6.QtGui import QFont

from src.core.timer import Timer

class TestPage(QWidget):
    def __init__(self, time_per_question, next_callback, on_finish_callback):
        super().__init__()
        self.timer = Timer(time_per_question)
        self.next_callback = next_callback

        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        self.timer_label = QLabel("Залишилось: 00:00")
        self.layout.addWidget(self.timer_label)

        self.timer.time_updated.connect(self.update_timer_label)
        self.timer.timeout_reached.connect(on_finish_callback)

    def render_question(self, question_data, current_idx, total_count):
        for i in reversed(range(self.layout.count())): 
            widget = self.layout.itemAt(i).widget()
            if widget: widget.setParent(None)

        if self.layout.indexOf(self.timer_label) == -1:
            self.layout.addWidget(self.timer_label)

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

    def update_timer_label(self, time_str):
        self.timer_label.setText(f"Залишилось: {time_str}")

    def start_session(self, q_count):
        self.timer.start(q_count)

    def end_session(self):
        self.timer.stop()
