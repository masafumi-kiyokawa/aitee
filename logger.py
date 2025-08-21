import sys
from logging import DEBUG, Formatter, Logger, StreamHandler, getLogger


def create_logger(name: str) -> Logger:
    logger = getLogger(name)
    handler = StreamHandler(sys.stdout)
    formatter = Formatter(
        fmt="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    logger.setLevel(DEBUG)
    return logger
