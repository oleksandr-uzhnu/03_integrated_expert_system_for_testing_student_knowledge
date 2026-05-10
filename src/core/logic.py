class TestAnalyzer:
    def __init__(self, questions_count):
        self.questions_count = questions_count
        self.status = ""
        self.interpretation = ""

    def analyze_unbiasedness(self, even_score, odd_score):
        bias = abs(even_score - odd_score)
        
        threshold = max(1, round(self.questions_count * 0.15))
        
        is_unbiased = bias <= threshold
        
        if is_unbiased:
            self.status = "ТАК (Системні знання)"
            self.interpretation = (
                "Результат визнано достовірним. Студент продемонстрував стабільний рівень "
                "знань в обох частинах тесту, що свідчить про системну підготовку."
            )
        else:
            self.status = f"НІ (Зміщення: різниця {bias} перевищує поріг {threshold})"
            self.interpretation = (
                "Результат визнано випадковим (зміщеним). Спостерігається суттєвий розрив "
                "між відповідями на різні групи питань. Рекомендується повторне тестування."
            )
            
        return is_unbiased

    def create_report_text(self, user_name, current_question_index, total_score):
        answered_text = "всі питання" if current_question_index >= self.questions_count else f"{current_question_index} питань"

        return (f"Студент: {user_name}\n"
                f"Дано відповідь на {answered_text}\n"
                f"Загальний результат: {total_score}/{self.questions_count}\n"
                f"Незміщеність (об'єктивність): {self.status}\n\n"
                f"Висновок:\n{self.interpretation}")
