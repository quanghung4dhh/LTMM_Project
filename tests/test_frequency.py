
import pytest

from src.cryptanalysis.frequency import (
    count_frequencies,
    calculate_frequencies,
    rank_frequencies,
)

from src.cryptanalysis.frequency import solve_linear_congruence

from src.cryptanalysis.frequency import (
    calculate_chi_squared,
    frequency_attack_caesar,
)

from src.cryptanalysis.frequency import (
    derive_affine_keys_from_pairs,
)

from src.mathematics.modular import gcd

from src.cryptanalysis.frequency import affine_frequency_attack
from src.classical.substitution import affine_encrypt


def test_count_frequencies_basic():
    assert count_frequencies("ABABAC") == {
        "A": 3,
        "B": 2,
        "C": 1,
    }


def test_count_frequencies_case_insensitive():
    assert count_frequencies("aAbBcC") == {
        "A": 2,
        "B": 2,
        "C": 2,
    }


def test_count_frequencies_ignores_punctuation_and_digits():
    assert count_frequencies("Hello, World! 123") == {
        "D": 1,
        "E": 1,
        "H": 1,
        "L": 3,
        "O": 2,
        "R": 1,
        "W": 1,
    }


def test_count_frequencies_ignores_unicode():
    assert count_frequencies("Hello é ß") == {
        "E": 1,
        "H": 1,
        "L": 2,
        "O": 1,
    }


@pytest.mark.parametrize("text", ["", "123 !@#", "é ß"])
def test_count_frequencies_empty_valid_input(text):
    assert count_frequencies(text) == {}


def test_calculate_frequencies_basic():
    result = calculate_frequencies("ABABAC")

    assert result["A"] == pytest.approx(0.5)
    assert result["B"] == pytest.approx(1 / 3)
    assert result["C"] == pytest.approx(1 / 6)


def test_calculate_frequencies_sum_to_one():
    result = calculate_frequencies("HELLO WORLD")

    assert sum(result.values()) == pytest.approx(1.0)


def test_calculate_frequencies_empty_input():
    assert calculate_frequencies("") == {}


def test_rank_frequencies_descending():
    assert rank_frequencies("ABABAC") == [
        ("A", 0.5),
        ("B", pytest.approx(1 / 3)),
        ("C", pytest.approx(1 / 6)),
    ]


def test_rank_frequencies_alphabetical_tie_break():
    assert rank_frequencies("CBAD") == [
        ("A", 0.25),
        ("B", 0.25),
        ("C", 0.25),
        ("D", 0.25),
    ]


def test_rank_frequencies_empty_input():
    assert rank_frequencies("") == []


@pytest.mark.parametrize("invalid_input", [None, 123, ["A", "B"]])
def test_frequency_functions_reject_non_string(invalid_input):
    with pytest.raises(TypeError):
        count_frequencies(invalid_input)

    with pytest.raises(TypeError):
        calculate_frequencies(invalid_input)

    with pytest.raises(TypeError):
        rank_frequencies(invalid_input)


def test_calculate_chi_squared_rejects_empty_valid_text():
    with pytest.raises(ValueError):
        calculate_chi_squared("123 !@#")


def test_calculate_chi_squared_returns_non_negative_score():
    score = calculate_chi_squared("THE QUICK BROWN FOX")

    assert score >= 0


def test_frequency_attack_returns_26_candidates():
    results = frequency_attack_caesar("KHOOR ZRUOG")

    assert len(results) == 26


def test_frequency_attack_candidates_are_sorted():
    results = frequency_attack_caesar("KHOOR ZRUOG")

    scores = [score for key, plaintext, score in results]

    assert scores == sorted(scores)


def test_frequency_attack_finds_correct_shift_on_long_text():
    plaintext = (
        "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG "
        "AND THIS IS A LONGER ENGLISH SENTENCE THAT "
        "CONTAINS MANY COMMON LETTERS"
    )

    ciphertext = "".join(
        chr((ord(char) - ord("A") + 3) % 26 + ord("A"))
        if "A" <= char <= "Z"
        else char
        for char in plaintext
    )

    results = frequency_attack_caesar(ciphertext)

    best_key, best_plaintext, best_score = results[0]

    assert best_key == 3
    assert best_plaintext == plaintext
    assert best_score >= 0


@pytest.mark.parametrize(
    "text",
    ["", "123 !@#", "é ß"],
)
def test_frequency_attack_returns_empty_for_no_valid_letters(text):
    assert frequency_attack_caesar(text) == []


@pytest.mark.parametrize(
    "invalid_input",
    [None, 123, ["A", "B"]],
)
def test_chi_squared_rejects_non_string(invalid_input):
    with pytest.raises(TypeError):
        calculate_chi_squared(invalid_input)


def test_solve_linear_congruence_multiple_solutions():
    assert solve_linear_congruence(4, 8, 12) == [
        2, 5, 8, 11
    ]


def test_solve_linear_congruence_no_solution():
    assert solve_linear_congruence(4, 7, 12) == []


def test_solve_linear_congruence_unique_solution():
    assert solve_linear_congruence(3, 6, 26) == [2]


def test_solve_linear_congruence_negative_coefficients():
    assert solve_linear_congruence(-3, 6, 26) == [24]


def test_solve_linear_congruence_invalid_modulus():
    with pytest.raises(ValueError):
        solve_linear_congruence(3, 6, 0)


@pytest.mark.parametrize(
    "a, b, modulus",
    [
        (True, 2, 26),
        (2, False, 26),
        (2, 3, True),
    ],
)
def test_solve_linear_congruence_rejects_boolean(
    a, b, modulus
):
    with pytest.raises(TypeError):
        solve_linear_congruence(a, b, modulus)


def test_derive_affine_key_from_two_pairs():
    # Encryption key: a = 5, b = 8.
    # E = 4 -> C = 2
    # T = 19 -> Z = 25
    results = derive_affine_keys_from_pairs(
        p1=4,
        c1=2,
        p2=19,
        c2=25,
    )

    assert (5, 8) in results


def test_derive_affine_key_rejects_non_invertible_a():
    # This mapping may produce a = 2, but gcd(2, 26) != 1.
    results = derive_affine_keys_from_pairs(
        p1=0,
        c1=0,
        p2=13,
        c2=0,
    )

    assert all(gcd(a, 26) == 1 for a, b in results)


def test_derive_affine_key_returns_empty_for_inconsistent_pairs():
    # Same plaintext character cannot map to two different
    # ciphertext characters under a deterministic Affine cipher.
    results = derive_affine_keys_from_pairs(
        p1=4,
        c1=2,
        p2=4,
        c2=3,
    )

    assert results == []


def test_derive_affine_key_rejects_invalid_character_value():
    with pytest.raises(ValueError):
        derive_affine_keys_from_pairs(
            p1=26,
            c1=2,
            p2=4,
            c2=25,
        )


def test_affine_frequency_attack_returns_candidates():
    results = affine_frequency_attack(
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ",
        top_n=8,
    )

    assert isinstance(results, list)

    for a, b, plaintext, score in results:
        assert gcd(a, 26) == 1
        assert 0 <= b < 26
        assert isinstance(plaintext, str)
        assert score >= 0


def test_affine_frequency_attack_candidates_are_sorted():
    results = affine_frequency_attack(
        "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG",
        top_n=8,
    )

    scores = [
        score
        for a, b, plaintext, score in results
    ]

    assert scores == sorted(scores)


def test_affine_frequency_attack_contains_valid_key():
    plaintext = "ABCDEFGHIJKLMNOPQRSTUVWXYZ" * 5
    ciphertext = affine_encrypt(plaintext, 5, 8)

    results = affine_frequency_attack(
        ciphertext,
        top_n=26,
    )

    candidate_keys = {
        (a, b)
        for a, b, _, _ in results
    }

    assert (5, 8) in candidate_keys


def test_affine_frequency_attack_empty_input():
    assert affine_frequency_attack("123 !@#") == []


@pytest.mark.parametrize(
    "invalid_input",
    [None, 123, ["A", "B"]],
)
def test_affine_frequency_attack_rejects_invalid_input(
    invalid_input,
):
    with pytest.raises(TypeError):
        affine_frequency_attack(invalid_input)


def test_affine_frequency_attack_rejects_invalid_top_n():
    with pytest.raises(ValueError):
        affine_frequency_attack("HELLO WORLD", top_n=0)

    with pytest.raises(ValueError):
        affine_frequency_attack("HELLO WORLD", top_n=27)

    with pytest.raises(TypeError):
        affine_frequency_attack("HELLO WORLD", top_n=True)
