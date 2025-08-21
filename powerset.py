"""べき集合計算"""

from itertools import chain, combinations

from logger import create_logger


def powerset_1(iterable):
    s = list(iterable)
    return list(chain.from_iterable(combinations(s, r) for r in range(len(s) + 1)))


if __name__ == "__main__":
    logger = create_logger("poweset")
    result_1 = powerset_1([1, 2, 3, 4, 5])
    logger.debug(result_1)
    logger.debug(len(result_1))
