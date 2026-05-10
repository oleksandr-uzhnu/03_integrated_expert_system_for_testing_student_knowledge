from PyQt6.QtCore import QTimer, QObject, pyqtSignal

class Timer(QObject):
    time_updated = pyqtSignal(str)
    timeout_reached = pyqtSignal()

    def __init__(self, time_per_question=20):
        super().__init__()
        self._timer = QTimer()
        self._timer.timeout.connect(self._handle_tick)
        self._time_left = 0
        self._time_per_question = time_per_question

    def start(self, questions_count):
        self._time_left = questions_count * self._time_per_question
        self._timer.start(1000)
        self._emit_time()

    def stop(self):
        self._timer.stop()

    def _handle_tick(self):
        if self._time_left > 0:
            self._time_left -= 1
            self._emit_time()
        else:
            self.stop()
            self.timeout_reached.emit()

    def _emit_time(self):
        mins, secs = divmod(self._time_left, 60)
        time_str = f"{mins:02d}:{secs:02d}"
        self.time_updated.emit(time_str)