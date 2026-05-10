import logging

class Logger:
    @staticmethod
    def get_logger(name, log_file="app.log"):
        logger = logging.getLogger(name)
        
        if logger.hasHandlers():
            return logger

        logger.setLevel(logging.INFO)
        
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setFormatter(formatter)
        
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
        
        return logger
