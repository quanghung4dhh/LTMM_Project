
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
