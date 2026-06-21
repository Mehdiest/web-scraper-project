import logging
import os
from datetime import datetime


def setup_logger(log_dir="logs", log_file="app.log"):
    """
    Creates a production-style logger for the entire application.

    Features:
    - File + console logging
    - Structured format
    - Automatic log directory creation
    """

    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    log_path = os.path.join(log_dir, log_file)

    logger = logging.getLogger("scraper_app")
    logger.setLevel(logging.INFO)

    # جلوگیری از duplicate logger
    if logger.handlers:
        return logger

    # Formatter حرفه‌ای
    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)s | %(module)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # File handler
    file_handler = logging.FileHandler(log_path)
    file_handler.setFormatter(formatter)

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    logger.info("Logger initialized successfully")

    return logger