from collections.abc import Iterator
from functools import reduce
from itertools import filterfalse, islice
from p1_Tudor_Robert import rnd_gen


def gen_rndtup(m: int) -> Iterator[tuple[int, int]]:
    """Generate an infinite sequence of random tuples (a, b) with 0 <= a <= b < m

    Parameters: m - the upper limit, not included
    Precondition: m > 0
    """
    rnd = rnd_gen(1, -1)
    while True:
        a = next(rnd) % m
        b = next(rnd) % m
        yield min(a, b), max(a, b)


def main() -> None:
    """Show parts b) - e)"""
    # b) first 8 tuples with a + b >= 6
    print(list(islice(filterfalse(lambda t: t[0] + t[1] < 6, gen_rndtup(10)), 8)))

    # c) first 8 tuples with 0 <= a <= b <= 100
    a_gen = (x % 101 for x in rnd_gen(1, -1))
    b_gen = (x % 101 for x in rnd_gen(2, -1))
    for t in islice(((a, b) for a, b in zip(a_gen, b_gen) if a <= b), 8):
        print(t)

    # d) first 10 numbers between 0 and 100 divisible by 13
    print(list(islice(filter(lambda x: x % 13 == 0, map(lambda x: x % 101, rnd_gen(1, -1))), 10)))

    # e) sum of the first 10 tuples with a + b >= 5
    tuples = islice(filter(lambda t: t[0] + t[1] >= 5, gen_rndtup(10)), 10)
    print(reduce(lambda s, t: tuple(map(lambda x, y: x + y, s, t)), tuples))


if __name__ == '__main__':
    main()
