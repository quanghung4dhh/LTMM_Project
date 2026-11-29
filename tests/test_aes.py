
import pytest

from src.modern.aes import (
    bytes_to_state,
    state_to_bytes,
    gf_multiply,
    gf_power,
    gf_inverse,
    rotate_byte_left,
    sub_byte,
    generate_sbox,
    generate_inverse_sbox,
    S_BOX,
    INV_S_BOX,
    sub_bytes,
    shift_rows,
    inv_shift_rows,
    inv_sub_bytes,
    mix_columns,
    inv_mix_columns,
    add_round_key,
    rot_word,
    sub_word,
    expand_key,
    RCON,
    encrypt_block,
    decrypt_block,
)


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


def test_gf_power():
    assert gf_power(0x02, 0) == 0x01
    assert gf_power(0x02, 1) == 0x02
    assert gf_power(0x02, 8) == 0x1B


def test_gf_inverse():
    assert gf_inverse(0x00) == 0x00

    for value in range(1, 256):
        inverse = gf_inverse(value)
        assert gf_multiply(value, inverse) == 0x01


def test_rotate_byte_left():
    assert rotate_byte_left(0x01, 1) == 0x02
    assert rotate_byte_left(0x80, 1) == 0x01
    assert rotate_byte_left(0x53, 4) == 0x35


def test_sub_byte_known_vectors():
    assert sub_byte(0x00) == 0x63
    assert sub_byte(0x53) == 0xED
    assert sub_byte(0xFF) == 0x16


def test_sbox_size():
    assert len(S_BOX) == 256
    assert len(INV_S_BOX) == 256


def test_sbox_is_permutation():
    assert len(set(S_BOX)) == 256


def test_inverse_sbox():
    for value in range(256):
        assert INV_S_BOX[S_BOX[value]] == value


def test_generate_sbox():
    assert generate_sbox() == S_BOX


def test_generate_inverse_sbox():
    assert generate_inverse_sbox(S_BOX) == INV_S_BOX


def test_sub_bytes_known_vector():
    state = [
        [0x00, 0x53, 0xFF, 0x00],
        [0x00, 0x53, 0xFF, 0x00],
        [0x00, 0x53, 0xFF, 0x00],
        [0x00, 0x53, 0xFF, 0x00],
    ]

    expected = [
        [0x63, 0xED, 0x16, 0x63],
        [0x63, 0xED, 0x16, 0x63],
        [0x63, 0xED, 0x16, 0x63],
        [0x63, 0xED, 0x16, 0x63],
    ]

    assert sub_bytes(state) == expected


def test_inv_sub_bytes_known_vector():
    state = [
        [0x63, 0xED, 0x16, 0x63],
        [0x63, 0xED, 0x16, 0x63],
        [0x63, 0xED, 0x16, 0x63],
        [0x63, 0xED, 0x16, 0x63],
    ]

    expected = [
        [0x00, 0x53, 0xFF, 0x00],
        [0x00, 0x53, 0xFF, 0x00],
        [0x00, 0x53, 0xFF, 0x00],
        [0x00, 0x53, 0xFF, 0x00],
    ]

    assert inv_sub_bytes(state) == expected


def test_sub_bytes_roundtrip():
    state = [
        [0x00, 0x11, 0x22, 0x33],
        [0x44, 0x55, 0x66, 0x77],
        [0x88, 0x99, 0xAA, 0xBB],
        [0xCC, 0xDD, 0xEE, 0xFF],
    ]

    encrypted = sub_bytes(state)
    decrypted = inv_sub_bytes(encrypted)

    assert decrypted == state


def test_sub_bytes_invalid_state():
    with pytest.raises(ValueError):
        sub_bytes([[0x00, 0x01]])

    with pytest.raises(ValueError):
        inv_sub_bytes([[0x100] * 4 for _ in range(4)])


def test_shift_rows_known_vector():
    state = [
        [0x00, 0x01, 0x02, 0x03],
        [0x10, 0x11, 0x12, 0x13],
        [0x20, 0x21, 0x22, 0x23],
        [0x30, 0x31, 0x32, 0x33],
    ]

    expected = [
        [0x00, 0x01, 0x02, 0x03],
        [0x11, 0x12, 0x13, 0x10],
        [0x22, 0x23, 0x20, 0x21],
        [0x33, 0x30, 0x31, 0x32],
    ]

    assert shift_rows(state) == expected


def test_inv_shift_rows_known_vector():
    state = [
        [0x00, 0x01, 0x02, 0x03],
        [0x11, 0x12, 0x13, 0x10],
        [0x22, 0x23, 0x20, 0x21],
        [0x33, 0x30, 0x31, 0x32],
    ]

    expected = [
        [0x00, 0x01, 0x02, 0x03],
        [0x10, 0x11, 0x12, 0x13],
        [0x20, 0x21, 0x22, 0x23],
        [0x30, 0x31, 0x32, 0x33],
    ]

    assert inv_shift_rows(state) == expected


def test_shift_rows_roundtrip():
    state = [
        [0x00, 0x11, 0x22, 0x33],
        [0x44, 0x55, 0x66, 0x77],
        [0x88, 0x99, 0xAA, 0xBB],
        [0xCC, 0xDD, 0xEE, 0xFF],
    ]

    shifted = shift_rows(state)

    assert inv_shift_rows(shifted) == state


def test_shift_rows_invalid_state():
    with pytest.raises(ValueError):
        shift_rows([[0x00, 0x01]])

    with pytest.raises(ValueError):
        inv_shift_rows([[0x100] * 4 for _ in range(4)])


def test_mix_columns_known_vector():
    state = [
        [0xD4, 0xE0, 0xB8, 0x1E],
        [0xBF, 0xB4, 0x41, 0x27],
        [0x5D, 0x52, 0x11, 0x98],
        [0x30, 0xAE, 0xF1, 0xE5],
    ]

    expected = [
        [0x04, 0xE0, 0x48, 0x28],
        [0x66, 0xCB, 0xF8, 0x06],
        [0x81, 0x19, 0xD3, 0x26],
        [0xE5, 0x9A, 0x7A, 0x4C],
    ]

    assert mix_columns(state) == expected


def test_inv_mix_columns_known_vector():
    state = [
        [0x04, 0xE0, 0x48, 0x28],
        [0x66, 0xCB, 0xF8, 0x06],
        [0x81, 0x19, 0xD3, 0x26],
        [0xE5, 0x9A, 0x7A, 0x4C],
    ]

    expected = [
        [0xD4, 0xE0, 0xB8, 0x1E],
        [0xBF, 0xB4, 0x41, 0x27],
        [0x5D, 0x52, 0x11, 0x98],
        [0x30, 0xAE, 0xF1, 0xE5],
    ]

    assert inv_mix_columns(state) == expected


def test_mix_columns_roundtrip():
    state = [
        [0x00, 0x11, 0x22, 0x33],
        [0x44, 0x55, 0x66, 0x77],
        [0x88, 0x99, 0xAA, 0xBB],
        [0xCC, 0xDD, 0xEE, 0xFF],
    ]

    transformed = mix_columns(state)

    assert inv_mix_columns(transformed) == state


def test_mix_columns_invalid_state():
    with pytest.raises(ValueError):
        mix_columns([[0x00, 0x01]])

    with pytest.raises(ValueError):
        inv_mix_columns([[0x100] * 4 for _ in range(4)])


def test_rot_word():
    assert rot_word(bytes.fromhex("09CF4F3C")) == bytes.fromhex(
        "CF4F3C09"
    )


def test_sub_word():
    assert sub_word(bytes.fromhex("CF4F3C09")) == bytes.fromhex(
        "8A84EB01"
    )


def test_add_round_key():
    plaintext = bytes.fromhex(
        "00112233445566778899AABBCCDDEEFF"
    )

    key = bytes.fromhex(
        "000102030405060708090A0B0C0D0E0F"
    )

    state = bytes_to_state(plaintext)

    result = add_round_key(state, key)

    expected = bytes(
        a ^ b for a, b in zip(plaintext, key)
    )

    assert state_to_bytes(result) == expected


def test_expand_key_known_vector():
    key = bytes.fromhex(
        "000102030405060708090A0B0C0D0E0F"
    )

    round_keys = expand_key(key)

    assert len(round_keys) == 11

    assert round_keys[0] == key

    assert round_keys[1] == bytes.fromhex(
        "D6AA74FDD2AF72FADAA678F1D6AB76FE"
    )

    assert round_keys[10] == bytes.fromhex(
        "13111D7FE3944A17F307A78B4D2B30C5"
    )


def test_expand_key_invalid_length():
    with pytest.raises(ValueError):
        expand_key(b"short")


def test_expand_key_invalid_type():
    with pytest.raises(TypeError):
        expand_key("000102030405060708090A0B0C0D0E0F")


def test_aes128_encryption_known_vector():
    key = bytes.fromhex(
        "000102030405060708090A0B0C0D0E0F"
    )

    plaintext = bytes.fromhex(
        "00112233445566778899AABBCCDDEEFF"
    )

    expected_ciphertext = bytes.fromhex(
        "69C4E0D86A7B0430D8CDB78070B4C55A"
    )

    assert encrypt_block(plaintext, key) == expected_ciphertext


def test_aes128_decryption_known_vector():
    key = bytes.fromhex(
        "000102030405060708090A0B0C0D0E0F"
    )

    ciphertext = bytes.fromhex(
        "69C4E0D86A7B0430D8CDB78070B4C55A"
    )

    expected_plaintext = bytes.fromhex(
        "00112233445566778899AABBCCDDEEFF"
    )

    assert decrypt_block(ciphertext, key) == expected_plaintext


def test_aes128_encryption_decryption_roundtrip():
    key = bytes.fromhex(
        "000102030405060708090A0B0C0D0E0F"
    )

    plaintext = bytes.fromhex(
        "00112233445566778899AABBCCDDEEFF"
    )

    ciphertext = encrypt_block(plaintext, key)
    decrypted = decrypt_block(ciphertext, key)

    assert decrypted == plaintext


def test_encrypt_block_invalid_length():
    key = bytes.fromhex(
        "000102030405060708090A0B0C0D0E0F"
    )

    with pytest.raises(ValueError):
        encrypt_block(b"short", key)


def test_decrypt_block_invalid_length():
    key = bytes.fromhex(
        "000102030405060708090A0B0C0D0E0F"
    )

    with pytest.raises(ValueError):
        decrypt_block(b"short", key)


def test_encrypt_block_invalid_key():
    with pytest.raises(ValueError):
        encrypt_block(b"\x00" * 16, b"short")


def test_decrypt_block_invalid_key():
    with pytest.raises(ValueError):
        decrypt_block(b"\x00" * 16, b"short")
