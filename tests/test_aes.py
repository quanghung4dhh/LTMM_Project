
from src.modern.aes import gf_multiply
import pytest

from src.modern.aes import bytes_to_state, state_to_bytes


def test_bytes_to_state_known_vector():
    block = bytes.fromhex(
        "00112233445566778899AABBCCDDEEFF"
    )

    expected = [
        [0x00, 0x44, 0x88, 0xCC],
        [0x11, 0x55, 0x99, 0xDD],
        [0x22, 0x66, 0xAA, 0xEE],
        [0x33, 0x77, 0xBB, 0xFF],
    ]

    assert bytes_to_state(block) == expected


def test_state_to_bytes_known_vector():
    state = [
        [0x00, 0x44, 0x88, 0xCC],
        [0x11, 0x55, 0x99, 0xDD],
        [0x22, 0x66, 0xAA, 0xEE],
        [0x33, 0x77, 0xBB, 0xFF],
    ]

    expected = bytes.fromhex(
        "00112233445566778899AABBCCDDEEFF"
    )

    assert state_to_bytes(state) == expected


def test_state_conversion_roundtrip():
    block = bytes(range(16))

    assert state_to_bytes(bytes_to_state(block)) == block


def test_bytes_to_state_invalid_length():
    with pytest.raises(ValueError):
        bytes_to_state(b"short")


def test_bytes_to_state_invalid_type():
    with pytest.raises(TypeError):
        bytes_to_state("0011223344556677")


def test_state_to_bytes_invalid_dimensions():
    with pytest.raises(ValueError):
        state_to_bytes([[0, 1], [2, 3]])


def test_state_to_bytes_invalid_byte():
    state = [[0] * 4 for _ in range(4)]
    state[0][0] = 256

    with pytest.raises(ValueError):
        state_to_bytes(state)


def test_gf_multiply_known_vector():
    # Standard AES finite-field multiplication example.
    assert gf_multiply(0x57, 0x13) == 0xFE


def test_gf_multiply_by_zero():
    assert gf_multiply(0x57, 0x00) == 0x00
    assert gf_multiply(0x00, 0x57) == 0x00


def test_gf_multiply_by_one():
    assert gf_multiply(0x57, 0x01) == 0x57
    assert gf_multiply(0xFF, 0x01) == 0xFF


def test_gf_multiply_commutative():
    assert gf_multiply(0x57, 0x83) == gf_multiply(0x83, 0x57)


def test_gf_multiply_reduction():
    # 0x80 * x = 0x1B in GF(2^8).
    assert gf_multiply(0x80, 0x02) == 0x1B


def test_gf_multiply_invalid_type():
    with pytest.raises(TypeError):
        gf_multiply("57", 0x13)

    with pytest.raises(TypeError):
        gf_multiply(0x57, True)


def test_gf_multiply_invalid_range():
    with pytest.raises(ValueError):
        gf_multiply(-1, 0x13)

    with pytest.raises(ValueError):
        gf_multiply(0x57, 256)
