
"""AES-128 block cipher implementation."""


def bytes_to_state(block: bytes) -> list[list[int]]:
    """
    Convert a 16-byte block into a 4x4 AES State matrix.

    AES fills the State column by column.
    """
    if not isinstance(block, bytes):
        raise TypeError("block must be bytes")

    if len(block) != 16:
        raise ValueError("AES block must contain exactly 16 bytes")

    state = [
        [block[4 * column + row] for column in range(4)]
        for row in range(4)
    ]

    return state


def state_to_bytes(state: list[list[int]]) -> bytes:
    """
    Convert a 4x4 AES State matrix back into 16 bytes.

    Bytes are extracted column by column.
    """
    if not isinstance(state, list):
        raise TypeError("state must be a list")

    if len(state) != 4:
        raise ValueError("state must have exactly 4 rows")

    for row in state:
        if not isinstance(row, list) or len(row) != 4:
            raise ValueError("each State row must contain 4 bytes")

        for value in row:
            if (
                not isinstance(value, int)
                or isinstance(value, bool)
            ):
                raise TypeError("State elements must be integers")

            if not 0 <= value <= 0xFF:
                raise ValueError("State elements must fit in 8 bits")

    return bytes(
        state[row][column]
        for column in range(4)
        for row in range(4)
    )


def gf_multiply(a: int, b: int) -> int:
    """
    Multiply two bytes in the AES finite field GF(2^8).

    The irreducible polynomial is:
        x^8 + x^4 + x^3 + x + 1 (0x11B)

    Args:
        a: First byte (0x00 to 0xFF).
        b: Second byte (0x00 to 0xFF).

    Returns:
        Product in GF(2^8), represented as one byte.
    """
    for name, value in (("a", a), ("b", b)):
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError(f"{name} must be an integer")

        if not 0 <= value <= 0xFF:
            raise ValueError(f"{name} must fit in 8 bits")

    result = 0

    for _ in range(8):
        # If the least significant bit of b is 1,
        # add a to the result using XOR.
        if b & 1:
            result ^= a

        # Check whether the highest bit of a is set.
        high_bit_set = a & 0x80

        # Multiply a by x (left shift).
        a = (a << 1) & 0xFF

        # Reduce modulo the AES irreducible polynomial.
        if high_bit_set:
            a ^= 0x1B

        # Divide b by x (right shift).
        b >>= 1

    return result
