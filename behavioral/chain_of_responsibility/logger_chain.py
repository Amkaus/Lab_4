from abc import ABC, abstractmethod
# Интерфейс обработчика
class Logger(ABC):
    def __init__(self, level):
        self.level = level
        self.next_logger = None

    def set_next(self, logger):
        self.next_logger = logger
        return logger

    def log_message(self, level, message):
        if self.level <= level:
            self.write(message)

        if self.next_logger is not None:
            self.next_logger.log_message(level, message)

    @abstractmethod
    def write(self, message):
        pass
# Конкретные обработчики
class ConsoleLogger(Logger):
    def __init__(self, level):
        super().__init__(level)

    def write(self, message):
        print(f"Консоль: {message}")


class FileLogger(Logger):
    def __init__(self, level):
        super().__init__(level)

    def write(self, message):
        print(f"Файл: {message}")

class ErrorLogger(Logger):
    def __init__(self, level):
        super().__init__(level)

    def write(self, message):
        print(f"Ошибка: {message}")

class LogLevel:
    INFO = 1
    DEBUG = 2
    ERROR = 3


def test_chain_of_responsibility():
    print("\n2. Цепочка обязанностей (Chain of Responsibility)")

    console_logger = ConsoleLogger(LogLevel.INFO)
    file_logger = FileLogger(LogLevel.DEBUG)
    error_logger = ErrorLogger(LogLevel.ERROR)

    console_logger.set_next(file_logger).set_next(error_logger)

    console_logger.log_message(LogLevel.INFO, "Это информационное сообщение")
    console_logger.log_message(LogLevel.DEBUG, "Это сообщение отладки")
    console_logger.log_message(LogLevel.ERROR, "Это сообщение об ошибке")