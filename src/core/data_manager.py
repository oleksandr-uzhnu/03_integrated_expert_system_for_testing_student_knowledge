import json
import sys
import os
from datetime import datetime

from .logger import Logger

data_manager_loger = Logger.get_logger('DATA_MANAGER')

class DataManager:
    @staticmethod
    def get_resource_path(relative_path):
        if hasattr(sys, '_MEIPASS'):
            return os.path.join(sys._MEIPASS, relative_path)
        
        return os.path.abspath(relative_path)

    @staticmethod
    def load_data(path, key=None):
        absolute_path = DataManager.get_resource_path(path)

        if not os.path.exists(absolute_path):
            data_manager_loger.warning(f"Файл {absolute_path} не знайдено.")
            return {}

        try:
            with open(absolute_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                if key == "items" and not isinstance(data.get("items"), list):
                    data_manager_loger.info("Невірний формат питань.")
                    raise ValueError("Невірний формат питань у файлі!")

                data_manager_loger.info(f"Файл {absolute_path} успішно завантажено.")
                return data.get(key, data) if key else data

        except Exception as e:
            data_manager_loger.error(f"Помилка при читанні {absolute_path}: {e}")
            return {}

    @staticmethod
    def save_report(directory, filename, content):
        try:
            if not os.path.exists(directory):
                os.makedirs(directory)
                data_manager_loger.info(f"Створено директорію для звітів: {directory}")

            full_path = os.path.join(directory, filename)

            with open(full_path, 'a', encoding='utf-8') as f:
                f.write(f"\n{'='*40}\n")
                f.write(f"Спроба від: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(content + "\n")

            data_manager_loger.info(f"Звіт збережено: {full_path}")
            return 2 if os.path.exists(full_path) else 1

        except Exception as e:
            data_manager_loger.error(f"Не вдалося зберегти звіт: {e}")
            return 0
