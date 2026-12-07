import logging

def get_logger(name: str) -> logging.Logger:
    """
    Get a logger with the specified name, configured with a standard format.
    """
    logger = logging.getLogger(name)
    # Configure root logger if no handlers are set up yet
    if not logging.getLogger().handlers:
        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )
    return logger
