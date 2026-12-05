from collections.abc import Iterator


class RndSeq:
    """An iterator over a sequence of pseudo-random numbers"""

    def __init__(self, x0: int, n: int) -> None:
        """Create a new sequence

        Parameters: x0 - the seed value; n - how many numbers to generate, infinite if n < 0
        Precondition: 0 <= x0 < 2**32
        """
        self.x = x0
        self.n = n

    def __iter__(self) -> 'RndSeq':
        """Return the iterator"""
        return self

    def __next__(self) -> int:
        """Return the next pseudo-random number

        Raises: StopIteration if n numbers were already generated
        """
        if self.n == 0:
            raise StopIteration
        self.n -= 1
        self.x = (22695477 * self.x + 1) % 2**32
        return self.x


def rnd_gen(x0: int, n: int) -> Iterator[int]:
    """Generate the same pseudo-random numbers as RndSeq

    Parameters: x0 - the seed value; n - how many numbers to generate, infinite if n < 0
    Precondition: 0 < x0 < 2**32
    """
    while n != 0:
        x0 = (22695477 * x0 + 1) % 2**32
        yield x0
        n -= 1


def main() -> None:
    """Print the first 10 numbers with seed 2 from the class and the generator"""
    print([i for i in RndSeq(2, 10)])
    print([i for i in rnd_gen(2, 10)])


if __name__ == '__main__':
    main()
