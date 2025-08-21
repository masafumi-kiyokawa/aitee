from pathlib import Path

from logger import create_logger


def differenceset_1(s1: set, s2: set):
    return s1 - s2


def differenceset_2(s1: set, s2: set):
    return s1.difference(s2)


def synmetric_differenceset(s1: set, s2: set):
    return s1.symmetric_difference(s2)


if __name__ == "__main__":
    logger = create_logger(Path(__file__).stem)
    s1 = set(range(1, 6))  # {1, 2, 3, 4, 5}
    s2 = set(range(3, 8))  # {3, 4, 5, 6, 7}

    result_1 = differenceset_1(s1, s2)
    logger.debug(result_1)
    logger.debug(len(result_1))

    result_2 = differenceset_2(s1, s2)
    logger.debug(result_2)
    logger.debug(len(result_2))

    result_3 = synmetric_differenceset(s1, s2)
    logger.debug(result_3)
    logger.debug(len(result_3))
