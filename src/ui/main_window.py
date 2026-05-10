from PyQt6.QtWidgets import QMainWindow, QStackedWidget, QMessageBox

from src.core.logic import TestAnalyzer
from src.core.data_manager import DataManager

from .login_page import LoginPage
from .test_page import TestPage
from .result_page import ResultPage

class ExpertSystemWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.config = DataManager.load_data('data/config.json', key="settings")
        self.questions = DataManager.load_data(self.config['questions_path'], key="items")

        self.analyzer = TestAnalyzer(len(self.questions))

        self.setWindowTitle(f"{self.config['app_name']} v{self.config['version']}")
        self.setMinimumSize(800, 500)

        self.current_q_idx = 0
        self.results_even = 0
        self.results_odd = 0
        self.user_name = ""

        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)

        self.login_page = LoginPage(self.start_test)
        self.test_page = TestPage(self.config["time_per_question"], self.handle_answer, self._handle_timeout)
        self.result_page = ResultPage(self.reset_app)

        self.stack.addWidget(self.login_page)
        self.stack.addWidget(self.test_page)
        self.stack.addWidget(self.result_page)

    def start_test(self, name):       
        self.user_name = name
        self.current_q_idx = 0
        self.results_even = 0
        self.results_odd = 0

        self.stack.setCurrentIndex(1)
        self.test_page.start_session(len(self.questions))
        self._update_test_ui()

    def _update_test_ui(self):
        if self.current_q_idx < len(self.questions):
            data = self.questions[self.current_q_idx]
            self.test_page.render_question(data, self.current_q_idx, len(self.questions))
        else:
            self.show_finish_page()

    def _handle_timeout(self):
        QMessageBox.warning(self, "Час вичерпано", "На жаль, час на тестування вийшов. Результати будуть збережені на основі вже наданих відповідей.")
        self.show_finish_page()

    def handle_answer(self, answer_text):
        correct_a = self.questions[self.current_q_idx]['answer']
        if answer_text == correct_a:
            if (self.current_q_idx + 1) % 2 == 0:
                self.results_even += 1
            else:
                self.results_odd += 1

        self.current_q_idx += 1
        self._update_test_ui()

    def show_finish_page(self):
        self.test_page.end_session()
        total_score = self.results_even + self.results_odd

        self.analyzer.analyze_unbiasedness(self.results_even, self.results_odd)

        report_content = self.analyzer.create_report_text(
            self.user_name,
            self.current_q_idx,
            total_score
        )

        file_name = f"res_{self.user_name.replace(' ', '_')}.txt"
        save_status = DataManager.save_report(
            self.config['results_dir'],
            file_name,
            report_content
        )

        self.result_page.display_results(report_content, save_status)
        self.stack.setCurrentIndex(2)

    def reset_app(self):
        self.stack.setCurrentIndex(0)
        self.login_page.name_input.clear()
