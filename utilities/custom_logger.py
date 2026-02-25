import logging
import os


class LogGen:
    @staticmethod
    def loggen():
        # 1. Create a logs directory if it doesn't exist
        if not os.path.exists("logs"):
            os.makedirs("logs")

        # 2. Set up the log file path and format
        # Format: Time - Level (INFO/ERROR) - Message
        path = os.path.join("logs", "automation.log")

        logging.basicConfig(
            filename=path,
            format='%(asctime)s: %(levelname)s: %(message)s',
            datefmt='%m/%d/%Y %I:%M:%S %p',
            force=True  # Overwrites existing config to prevent duplicate logs
        )

        logger = logging.getLogger()
        logger.setLevel(logging.INFO)  # Set the default threshold
        return logger