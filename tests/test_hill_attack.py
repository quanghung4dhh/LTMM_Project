
import pytest

from src.classical.hill import hill_encrypt
from src.cryptanalysis.hill_attack import (
    hill_brute_force_2x2,
    VALID_2X2_KEY_COUNT,
)
from src.mathematics.modular import gcd


KEY_2X2 = [[3, 3], [2, 5]]


def test_hill_attack_returns_ranked_candidates():
    plaintext = (
        "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG "
        "THIS IS A LONGER ENGLISH TEXT FOR TESTING "
    ) * 3

    ciphertext, padding = hill_encrypt(plaintext, KEY_2X2)

    # Hill attack ranks candidates using the ciphertext.
    results = hill_brute_force_2x2(ciphertext, top_n=5)

    assert len(results) == 5

    scores = [score for key, text, score in results]
    assert scores == sorted(scores)

    for key, candidate_plaintext, score in results:
        assert len(key) == 2
        assert all(len(row) == 2 for row in key)
        assert gcd(
            (key[0][0] * key[1][1] - key[0][1] * key[1][0]) % 26,
            26,
        ) == 1
        assert isinstance(candidate_plaintext, str)
        assert score >= 0


def test_hill_attack_returns_requested_number_of_candidates():
    ciphertext, _ = hill_encrypt("HELP", KEY_2X2)

    results = hill_brute_force_2x2(ciphertext, top_n=3)

    assert len(results) == 3


def test_hill_attack_empty_input():
    assert hill_brute_force_2x2("") == []
    assert hill_brute_force_2x2("123 !@#") == []


def test_hill_attack_rejects_odd_letter_count():
    with pytest.raises(ValueError, match="divisible by 2"):
        hill_brute_force_2x2("ABC")


@pytest.mark.parametrize("invalid_input", [None, 123, b"HELP"])
def test_hill_attack_rejects_invalid_ciphertext(invalid_input):
    with pytest.raises(TypeError, match="ciphertext must be a string"):
        hill_brute_force_2x2(invalid_input)


@pytest.mark.parametrize("invalid_top_n", [0, -1, VALID_2X2_KEY_COUNT + 1])
def test_hill_attack_rejects_invalid_top_n(invalid_top_n):
    with pytest.raises(ValueError):
        hill_brute_force_2x2("HIAT", top_n=invalid_top_n)


@pytest.mark.parametrize("invalid_top_n", [True, 1.5, "10", None])
def test_hill_attack_rejects_invalid_top_n_type(invalid_top_n):
    with pytest.raises(TypeError):
        hill_brute_force_2x2("HIAT", top_n=invalid_top_n)
