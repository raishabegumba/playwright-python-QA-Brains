import logging
import os
from pathlib import Path

try:
    import colorlog
except ImportError:
    colorlog = None


LOG_DIR = Path("reports/logs")
LOG_DIR.mkdir(parents=True, exist_ok=True)


def _file_handler():
    file_path = LOG_DIR / "automation.log"

    handler = logging.FileHandler(file_path, encoding="utf-8")
    handler.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    handler.setFormatter(formatter)
    return handler


def _console_handler():
    handler = logging.StreamHandler()
    handler.setLevel(logging.INFO)

    if colorlog:
        formatter = colorlog.ColoredFormatter(
            "%(log_color)s%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
            datefmt="%H:%M:%S",
            log_colors={
                "DEBUG": "cyan",
                "INFO": "green",
                "WARNING": "yellow",
                "ERROR": "red",
                "CRITICAL": "bold_red"
            }
        )
    else:
        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
            datefmt="%H:%M:%S"
        )

    handler.setFormatter(formatter)
    return handler


def get_logger(name="framework"):
    """
    Reusable logger creator.
    Example:
        log = get_logger(__name__)
        log.info("Started")
    """

    logger = logging.getLogger(name)

    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)
    logger.propagate = False

    logger.addHandler(_console_handler())
    logger.addHandler(_file_handler())

    return logger


class Logger:
    """
    Static logger wrapper for step definitions.
    Provides convenient logging methods used throughout the framework.
    """
    
    _logger = get_logger("step_logger")
    
    @staticmethod
    def log_test_start(message):
        """Log test start message"""
        Logger._logger.info(f"TEST START: {message}")
    
    @staticmethod
    def log_step(message):
        """Log step execution message"""
        Logger._logger.info(f"STEP: {message}")
    
    @staticmethod
    def log_info(message):
        """Log informational message"""
        Logger._logger.info(f"INFO: {message}")
    
    @staticmethod
    def log_warning(message):
        """Log warning message"""
        Logger._logger.warning(f"WARNING: {message}")
    
    @staticmethod
    def log_error(message):
        """Log error message"""
        Logger._logger.error(f"ERROR: {message}")
    
    @staticmethod
    def log_debug(message):
        """Log debug message"""
        Logger._logger.debug(f"DEBUG: {message}")