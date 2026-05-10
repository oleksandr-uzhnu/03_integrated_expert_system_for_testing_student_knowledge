import math

class TestAnalyzer:
    def __init__(self, questions_count):
        self.questions_count = questions_count
        self.status = ""
        self.interpretation = ""

    def analyze_unbiasedness(self, even_score, odd_score):
        total_correct = even_score + odd_score
        bias = abs(even_score - odd_score)
        threshold = math.ceil(self.questions_count * 0.15)
        
        if total_correct == 0:
            self.status = "Знання відсутні або незадовільні"
            self.interpretation = "Ви не надали жодної правильної відповіді. Аналіз системності неможливий."
            return

        if bias <= threshold:
            self.status = "Системні знання (Незміщені)"
            self.interpretation = f"Різниця {bias} не перевищує поріг {threshold}. Ваші відповіді послідовні."
        else:
            self.status = "Зміщені знання (Випадковий результат)"
            self.interpretation = f"Різниця {bias} перевищує поріг {threshold}. Можливо, ви вгадували відповіді."

    def create_report_text(self, user_name, current_question_index, total_score):
        answered_text = "всі питання" if current_question_index >= self.questions_count else f"{current_question_index} питань"

        return (f"Студент: {user_name}\n"
                f"Дано відповідь на {answered_text}\n"
                f"Загальний результат: {total_score}/{self.questions_count}\n"
                f"Незміщеність (об'єктивність): {self.status}\n\n"
                f"Висновок:\n{self.interpretation}")
