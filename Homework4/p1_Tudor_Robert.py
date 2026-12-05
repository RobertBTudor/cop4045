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
