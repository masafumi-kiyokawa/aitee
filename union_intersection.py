from pathlib import Path

from logger import create_logger


def unionset_1(s1: set, s2: set):
    return s1 | s2


def unionset_2(s1: set, s2: set):
    return s1.union(s2)


def intersectionset_1(s1: set, s2: set):
    return s1 & s2


def intersectionset_2(s1: set, s2: set):
    return s1.intersection(s2)


if __name__ == "__main__":
    logger = create_logger(Path(__file__).stem)
    s1 = set(range(1, 6))  # {1, 2, 3, 4, 5}
    s2 = set(range(3, 8))  # {3, 4, 5, 6, 7}

    result_1 = unionset_1(s1, s2)
    logger.debug(result_1)
    logger.debug(len(result_1))

    result_2 = unionset_2(s1, s2)
    logger.debug(result_2)
    logger.debug(len(result_2))

    result_3 = intersectionset_1(s1, s2)
    logger.debug(result_3)
    logger.debug(len(result_3))

    result_4 = intersectionset_2(s1, s2)
    logger.debug(result_4)
    logger.debug(len(result_4))
