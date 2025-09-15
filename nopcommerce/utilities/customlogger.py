import logging
import os

class Loggen:
    @staticmethod
    def loggen():
        log_path = os.path.join(os.getcwd(), "Logs", "automation.log")
        os.makedirs(os.path.dirname(log_path), exist_ok=True)  # ensure Logs dir exists

        logging.basicConfig(
            filename=log_path,
            format="%(asctime)s: %(levelname)s: %(message)s",
            datefmt="%m/%d/%Y %I:%M:%S %p"
        )
        logger = logging.getLogger()
        logger.setLevel(logging.INFO)
        return logger