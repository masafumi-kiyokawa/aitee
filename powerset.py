"""べき集合計算"""

from itertools import chain, combinations
from pathlib import Path

from logger import create_logger


def powerset_1(iterable) -> list[tuple]:
    """pythonのitertools.combinationsを使用

    combinations(s, r)はsに含まれる長さrの部分集合を返す
    sの長さ分combinationsにかけることでべき集合が得られる

    https://docs.python.org/ja/3.13/library/itertools.html#itertools.combinations
    """
    s = list(iterable)
    return list(chain.from_iterable(combinations(s, r) for r in range(len(s) + 1)))


def powerset_2(s: list) -> list[list]:
    """要素xを含む集合のべき集合は「元のべき集合」+「元のべき集合の各要素にxを追加した集合」

    再帰的に呼び出して以下のように要素を追加していく
    空集合: [[]]
    5: [[]] + [[5]] => [[], [5]]
    4: [[], [5]] + [[4], [4, 5]]=> [[], [5], [4], [4, 5]]
    ...
    """
    if not s:
        return [[]]
    rest = powerset_2(s[1:])
    return rest + [[s[0], *r] for r in rest]


def powerset_3(s: list):
    """ビットのON/OFFで要素内/外を表現する

    2進数でnビット左シフトすることは10進数で2のn乗倍することを意味する(基数が2なので)
    e.g. (101)2 = 5 の時1ビット左シフト (1010)2 = 5*2 = 10
    要素の数分1を左ビットシフトすることはべき集合の要素数を計算するのと同義
    あとは各要素に対応する要素の組み合わせを出せば良い

    n=3でiが5の場合を例にすると、[s[j] for j in range(n) if (i & (1 << j))]は以下の作業を行なっている
    i=5=(101)2
    j=0のとき1<<0=(1)2、(101)2&(1)2=(1)2でTrueなのでs[0]を要素に追加する
    j=1のとき1<<1=(10)2、(101)2&(10)2=(0)2でTrueなのでs[1]は要素に追加しない
    j=2のとき1<<2=(100)2、(101)2&(100)2=(100)2でTrueなのでs[2]を要素に追加する
    そのためsubset=[1, 3]となる
    このようにしてiが0~2^3-1のときの要素の組み合わせをそれぞれ算出する
    """
    n = len(s)
    result = []
    for i in range(1 << n):
        subset = [s[j] for j in range(n) if (i & (1 << j))]
        result.append(subset)
    return result


if __name__ == "__main__":
    logger = create_logger(Path(__file__).stem)
    s = list(range(1, 6))  # [1, 2, 3, 4, 5]

    result_1 = powerset_1(s)
    logger.debug(result_1)
    logger.debug(len(result_1))

    result_2 = powerset_2(s)
    logger.debug(result_2)
    logger.debug(len(result_2))

    result_3 = powerset_3(s)
    logger.debug(result_3)
    logger.debug(len(result_3))
