import os
import logging
from datetime import datetime
import sys

# Base directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Logs directory
logs_dir = os.path.join(BASE_DIR, "logs")
os.makedirs(logs_dir, exist_ok=True)

# Log file name
log_file = os.path.join(
    logs_dir, f"log_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log"
)

# Logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler(),
    ],
)

logger = logging.getLogger(__name__)


class CustomException(Exception):
    def __init__(self, error_message, error_detail: sys):
        self.error_message = self.get_detailed_error(error_message, error_detail)
        super().__init__(self.error_message)

    @staticmethod
    def get_detailed_error(error_message, error_detail: sys):
        _, _, exc_tb = error_detail.exc_info()

        if exc_tb is None:
            return error_message

        file_name = exc_tb.tb_frame.f_code.co_filename
        line_number = exc_tb.tb_lineno

        return (
            f"Error occurred in file [{file_name}] "
            f"at line [{line_number}] "
            f"with message: {error_message}"
        )


try:
    x = 1 / 0
except Exception:
    logger.error("Exception occurred", exc_info=True)
    raise CustomException("Division by zero", sys)
