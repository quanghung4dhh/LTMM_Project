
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


def gf_power(a: int, exponent: int) -> int:
    """
    Compute a^exponent in GF(2^8).
    """
    if not isinstance(exponent, int) or isinstance(exponent, bool):
        raise TypeError("exponent must be an integer")

    if exponent < 0:
        raise ValueError("exponent must be non-negative")

    if not isinstance(a, int) or isinstance(a, bool):
        raise TypeError("a must be an integer")

    if not 0 <= a <= 0xFF:
        raise ValueError("a must fit in 8 bits")

    result = 1

    while exponent > 0:
        if exponent & 1:
            result = gf_multiply(result, a)

        a = gf_multiply(a, a)
        exponent >>= 1

    return result


def gf_inverse(a: int) -> int:
    """
    Find the multiplicative inverse of a in GF(2^8).

    The inverse of zero is defined as zero for AES S-box construction.
    """
    if not isinstance(a, int) or isinstance(a, bool):
        raise TypeError("a must be an integer")

    if not 0 <= a <= 0xFF:
        raise ValueError("a must fit in 8 bits")

    if a == 0:
        return 0

    return gf_power(a, 254)


def rotate_byte_left(value: int, shift: int) -> int:
    """
    Rotate an 8-bit value to the left.
    """
    if not isinstance(value, int) or isinstance(value, bool):
        raise TypeError("value must be an integer")

    if not 0 <= value <= 0xFF:
        raise ValueError("value must fit in 8 bits")

    if not isinstance(shift, int) or isinstance(shift, bool):
        raise TypeError("shift must be an integer")

    shift %= 8

    return (
        (value << shift) |
        (value >> (8 - shift))
    ) & 0xFF


def sub_byte(value: int) -> int:
    """
    Apply the AES S-box transformation to one byte.
    """
    inverse = gf_inverse(value)

    result = (
        inverse
        ^ rotate_byte_left(inverse, 1)
        ^ rotate_byte_left(inverse, 2)
        ^ rotate_byte_left(inverse, 3)
        ^ rotate_byte_left(inverse, 4)
        ^ 0x63
    )

    return result


def generate_sbox() -> tuple[int, ...]:
    """
    Generate the AES S-box using GF(2^8) inversion
    and the affine transformation.
    """
    return tuple(sub_byte(value) for value in range(256))


def generate_inverse_sbox(
    sbox: tuple[int, ...]
) -> tuple[int, ...]:
    """
    Generate the inverse AES S-box from the S-box.
    """
    if len(sbox) != 256:
        raise ValueError("S-box must contain exactly 256 entries")

    if any(
        not isinstance(value, int)
        or isinstance(value, bool)
        or not 0 <= value <= 0xFF
        for value in sbox
    ):
        raise ValueError("S-box entries must be bytes")

    if len(set(sbox)) != 256:
        raise ValueError("S-box must be a permutation of all bytes")

    inverse = [0] * 256

    for index, value in enumerate(sbox):
        inverse[value] = index

    return tuple(inverse)


S_BOX = generate_sbox()
INV_S_BOX = generate_inverse_sbox(S_BOX)


def sub_bytes(state: list[list[int]]) -> list[list[int]]:
    """
    Apply AES SubBytes transformation to the State matrix.

    Each byte is substituted using the AES S-box.
    """
    state_to_bytes(state)  # Validate State dimensions and values.

    return [
        [S_BOX[value] for value in row]
        for row in state
    ]


def inv_sub_bytes(state: list[list[int]]) -> list[list[int]]:
    """
    Apply AES InvSubBytes transformation to the State matrix.

    Each byte is substituted using the inverse AES S-box.
    """
    state_to_bytes(state)  # Validate State dimensions and values.

    return [
        [INV_S_BOX[value] for value in row]
        for row in state
    ]


def shift_rows(state: list[list[int]]) -> list[list[int]]:
    """
    Apply AES ShiftRows transformation.

    Row 0: no shift
    Row 1: shift left by 1 byte
    Row 2: shift left by 2 bytes
    Row 3: shift left by 3 bytes
    """
    state_to_bytes(state)

    return [
        state[row][row:] + state[row][:row]
        for row in range(4)
    ]


def inv_shift_rows(state: list[list[int]]) -> list[list[int]]:
    """
    Apply AES InvShiftRows transformation.

    Row 0: no shift
    Row 1: shift right by 1 byte
    Row 2: shift right by 2 bytes
    Row 3: shift right by 3 bytes
    """
    state_to_bytes(state)

    return [
        state[row][-row:] + state[row][:-row]
        if row > 0
        else state[row][:]
        for row in range(4)
    ]


def mix_columns(state: list[list[int]]) -> list[list[int]]:
    """
    Apply AES MixColumns transformation.

    Each column is multiplied by the fixed AES
    MixColumns matrix in GF(2^8).
    """
    state_to_bytes(state)

    result = [[0] * 4 for _ in range(4)]

    for column in range(4):
        a0 = state[0][column]
        a1 = state[1][column]
        a2 = state[2][column]
        a3 = state[3][column]

        result[0][column] = (
            gf_multiply(0x02, a0)
            ^ gf_multiply(0x03, a1)
            ^ a2
            ^ a3
        )

        result[1][column] = (
            a0
            ^ gf_multiply(0x02, a1)
            ^ gf_multiply(0x03, a2)
            ^ a3
        )

        result[2][column] = (
            a0
            ^ a1
            ^ gf_multiply(0x02, a2)
            ^ gf_multiply(0x03, a3)
        )

        result[3][column] = (
            gf_multiply(0x03, a0)
            ^ a1
            ^ a2
            ^ gf_multiply(0x02, a3)
        )

    return result


def inv_mix_columns(state: list[list[int]]) -> list[list[int]]:
    """
    Apply AES InvMixColumns transformation.

    This is the inverse of MixColumns and uses
    the inverse AES matrix in GF(2^8).
    """
    state_to_bytes(state)

    result = [[0] * 4 for _ in range(4)]

    for column in range(4):
        a0 = state[0][column]
        a1 = state[1][column]
        a2 = state[2][column]
        a3 = state[3][column]

        result[0][column] = (
            gf_multiply(0x0E, a0)
            ^ gf_multiply(0x0B, a1)
            ^ gf_multiply(0x0D, a2)
            ^ gf_multiply(0x09, a3)
        )

        result[1][column] = (
            gf_multiply(0x09, a0)
            ^ gf_multiply(0x0E, a1)
            ^ gf_multiply(0x0B, a2)
            ^ gf_multiply(0x0D, a3)
        )

        result[2][column] = (
            gf_multiply(0x0D, a0)
            ^ gf_multiply(0x09, a1)
            ^ gf_multiply(0x0E, a2)
            ^ gf_multiply(0x0B, a3)
        )

        result[3][column] = (
            gf_multiply(0x0B, a0)
            ^ gf_multiply(0x0D, a1)
            ^ gf_multiply(0x09, a2)
            ^ gf_multiply(0x0E, a3)
        )

    return result


def add_round_key(
    state: list[list[int]],
    round_key: bytes,
) -> list[list[int]]:
    """
    Apply the AES AddRoundKey transformation.

    The State is XORed with a 16-byte round key.
    """
    state_to_bytes(state)

    key_state = bytes_to_state(round_key)

    return [
        [
            state[row][column] ^ key_state[row][column]
            for column in range(4)
        ]
        for row in range(4)
    ]


def rot_word(word: bytes) -> bytes:
    """
    Rotate a 4-byte word left by one byte.
    """
    if not isinstance(word, bytes):
        raise TypeError("word must be bytes")

    if len(word) != 4:
        raise ValueError("word must contain exactly 4 bytes")

    return word[1:] + word[:1]


def sub_word(word: bytes) -> bytes:
    """
    Apply the AES S-box to each byte of a 4-byte word.
    """
    if not isinstance(word, bytes):
        raise TypeError("word must be bytes")

    if len(word) != 4:
        raise ValueError("word must contain exactly 4 bytes")

    return bytes(S_BOX[value] for value in word)


RCON = (
    0x00,
    0x01,
    0x02,
    0x04,
    0x08,
    0x10,
    0x20,
    0x40,
    0x80,
    0x1B,
    0x36,
)


def expand_key(key: bytes) -> list[bytes]:
    """
    Expand a 128-bit AES key into 11 round keys.

    AES-128 generates 44 words (4 bytes each),
    which are grouped into 11 round keys.
    """
    if not isinstance(key, bytes):
        raise TypeError("key must be bytes")

    if len(key) != 16:
        raise ValueError("AES-128 key must contain exactly 16 bytes")

    # Split the original key into four 4-byte words.
    words = [
        key[i:i + 4]
        for i in range(0, 16, 4)
    ]

    # Generate the remaining 40 words.
    for i in range(4, 44):
        temp = words[i - 1]

        if i % 4 == 0:
            # RotWord
            temp = rot_word(temp)

            # SubWord
            temp = sub_word(temp)

            # XOR the first byte with Rcon.
            temp = bytes([
                temp[0] ^ RCON[i // 4],
                temp[1],
                temp[2],
                temp[3],
            ])

        # W[i] = W[i-4] XOR temp
        new_word = bytes(
            words[i - 4][j] ^ temp[j]
            for j in range(4)
        )

        words.append(new_word)

    # Group every four words into one 16-byte round key.
    round_keys = [
        b"".join(words[4 * round_index:4 * round_index + 4])
        for round_index in range(11)
    ]

    return round_keys


def encrypt_block(block: bytes, key: bytes) -> bytes:
    """
    Encrypt one 16-byte block using AES-128.

    Args:
        block: 16-byte plaintext block.
        key: 16-byte AES-128 encryption key.

    Returns:
        16-byte ciphertext block.
    """
    if not isinstance(block, bytes):
        raise TypeError("block must be bytes")

    if len(block) != 16:
        raise ValueError("AES block must contain exactly 16 bytes")

    # Generate 11 round keys.
    round_keys = expand_key(key)

    # Convert plaintext into AES State.
    state = bytes_to_state(block)

    # Initial AddRoundKey.
    state = add_round_key(state, round_keys[0])

    # Main rounds: 1 to 9.
    for round_index in range(1, 10):
        state = sub_bytes(state)
        state = shift_rows(state)
        state = mix_columns(state)
        state = add_round_key(state, round_keys[round_index])

    # Final round: no MixColumns.
    state = sub_bytes(state)
    state = shift_rows(state)
    state = add_round_key(state, round_keys[10])

    return state_to_bytes(state)


def decrypt_block(block: bytes, key: bytes) -> bytes:
    """
    Decrypt one 16-byte block using AES-128.

    Args:
        block: 16-byte ciphertext block.
        key: 16-byte AES-128 encryption key.

    Returns:
        16-byte plaintext block.
    """
    if not isinstance(block, bytes):
        raise TypeError("block must be bytes")

    if len(block) != 16:
        raise ValueError("AES block must contain exactly 16 bytes")

    # Generate 11 round keys.
    round_keys = expand_key(key)

    # Convert ciphertext into AES State.
    state = bytes_to_state(block)

    # Initial AddRoundKey using the last round key.
    state = add_round_key(state, round_keys[10])

    # Main rounds: 9 down to 1.
    for round_index in range(9, 0, -1):
        state = inv_shift_rows(state)
        state = inv_sub_bytes(state)
        state = add_round_key(state, round_keys[round_index])
        state = inv_mix_columns(state)

    # Final round: no InvMixColumns.
    state = inv_shift_rows(state)
    state = inv_sub_bytes(state)
    state = add_round_key(state, round_keys[0])

    return state_to_bytes(state)
