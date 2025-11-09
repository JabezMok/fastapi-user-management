import logging
import os

# Ensure log directory exists
os.makedirs("app/logs", exist_ok=True)

logger = logging.getLogger("app_logger")
logger.setLevel(logging.DEBUG)

formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")

file_handler = logging.FileHandler("app/logs/app.log")
file_handler.setFormatter(formatter)

logger.addHandler(file_handler)