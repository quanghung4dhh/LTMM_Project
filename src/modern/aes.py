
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
