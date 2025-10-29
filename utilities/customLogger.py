import logging
from pathlib import Path

class LogGen:
    @staticmethod
    def loggen():
        log_dir = Path(__file__).resolve().parents[1] / "Logs"
        log_dir.mkdir(parents=True, exist_ok=True)
        log_file = log_dir / "test_log.log"

        logger = logging.getLogger("BlueEye")
        if not logger.handlers:  # avoid duplicate logs
            handler = logging.FileHandler(log_file, encoding="utf-8")
            formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            logger.setLevel(logging.INFO)

        return logger

