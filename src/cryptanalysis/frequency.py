
from collections import Counter
import string
from src.mathematics.modular import gcd, mod_inverse
from src.classical.substitution import (
    shift_decrypt,
    affine_decrypt,
)


def _extract_valid_letters(text: str) -> str:
    """
    Extract valid English ASCII letters (A-Z) from input text.

    The function ignores spaces, punctuation, digits,
    and all non-ASCII alphabetic characters.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    return "".join(
        char.upper()
        for char in text
        if ("A" <= char <= "Z") or ("a" <= char <= "z")
    )


def solve_linear_congruence(
    a: int,
    b: int,
    modulus: int,
) -> list[int]:
    """
    Solve the linear congruence:

        a * x ≡ b (mod modulus)

    Return all solutions in the range 0 .. modulus - 1.

    A solution exists if and only if gcd(a, modulus)
    divides b.
    """
    # Validate integer inputs. bool is intentionally rejected.
    for name, value in (
        ("a", a),
        ("b", b),
        ("modulus", modulus),
    ):
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError(f"{name} must be an integer")

    if modulus <= 0:
        raise ValueError("modulus must be positive")

    # Find the greatest common divisor.
    d = gcd(a, modulus)

    # No solution exists if d does not divide b.
    if b % d != 0:
        return []

    # Reduce the congruence by dividing by d.
    reduced_a = a // d
    reduced_b = b // d
    reduced_modulus = modulus // d

    # Handle the special case where reduced modulus is 1.
    if reduced_modulus == 1:
        return list(range(d))

    # Find the inverse of reduced_a modulo reduced_modulus.
    inverse_a = mod_inverse(
        reduced_a,
        reduced_modulus,
    )

    # Calculate one solution.
    x0 = (reduced_b * inverse_a) % reduced_modulus

    # Generate all d solutions modulo the original modulus.
    return sorted(
        x0 + k * reduced_modulus
        for k in range(d)
    )


def derive_affine_keys_from_pairs(
    p1: int,
    c1: int,
    p2: int,
    c2: int,
) -> list[tuple[int, int]]:
    """
    Derive valid Affine keys (a, b) from two
    plaintext-ciphertext character mappings.

    The mappings must satisfy:

        c1 = (a * p1 + b) mod 26
        c2 = (a * p2 + b) mod 26

    Only keys with gcd(a, 26) == 1 are returned.
    """
    values = (p1, c1, p2, c2)

    for value in values:
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("Character values must be integers")

        if not 0 <= value < 26:
            raise ValueError(
                "Character values must be between 0 and 25"
            )

    # Subtract the two Affine equations:
    # a * (p1 - p2) = c1 - c2 (mod 26).
    possible_a = solve_linear_congruence(
        p1 - p2,
        c1 - c2,
        26,
    )

    keys = []

    for a in possible_a:
        # Affine requires an invertible multiplicative key.
        if gcd(a, 26) != 1:
            continue

        # Calculate the additive key.
        b = (c1 - a * p1) % 26

        # Verify both original mappings.
        if (a * p1 + b) % 26 != c1:
            continue

        if (a * p2 + b) % 26 != c2:
            continue

        keys.append((a, b))

    return sorted(set(keys))


def count_frequencies(text: str) -> dict[str, int]:
    """
    Count the occurrences of each valid English letter.

    Args:
        text: Input text.

    Returns:
        Dictionary mapping each occurring letter to its count.
    """
    letters = _extract_valid_letters(text)

    # Counter counts the occurrences of each character.
    counts = Counter(letters)

    # Return keys in alphabetical order for consistent results.
    return dict(sorted(counts.items()))


def calculate_frequencies(text: str) -> dict[str, float]:
    """
    Calculate the relative frequency of each valid English letter.

    Args:
        text: Input text.

    Returns:
        Dictionary mapping each occurring letter to its relative frequency.
        The sum of frequencies is 1 when at least one valid letter exists.
    """
    counts = count_frequencies(text)
    total = sum(counts.values())

    if total == 0:
        return {}

    return {
        letter: count / total
        for letter, count in counts.items()
    }


def rank_frequencies(text: str) -> list[tuple[str, float]]:
    """
    Rank letters by relative frequency in descending order.

    When two letters have the same frequency, alphabetical order
    is used as the tie-breaker.

    Args:
        text: Input text.

    Returns:
        List of (letter, relative_frequency) tuples.
    """
    frequencies = calculate_frequencies(text)

    return sorted(
        frequencies.items(),
        key=lambda item: (-item[1], item[0])
    )


# Standard English letter frequencies (A-Z).
# Values represent relative frequencies and sum approximately to 1.
ENGLISH_LETTER_FREQUENCIES = {
    "A": 0.08167,
    "B": 0.01492,
    "C": 0.02782,
    "D": 0.04253,
    "E": 0.12702,
    "F": 0.02228,
    "G": 0.02015,
    "H": 0.06094,
    "I": 0.06966,
    "J": 0.00153,
    "K": 0.00772,
    "L": 0.04025,
    "M": 0.02406,
    "N": 0.06749,
    "O": 0.07507,
    "P": 0.01929,
    "Q": 0.00095,
    "R": 0.05987,
    "S": 0.06327,
    "T": 0.09056,
    "U": 0.02758,
    "V": 0.00978,
    "W": 0.02360,
    "X": 0.00150,
    "Y": 0.01974,
    "Z": 0.00074,
}


def calculate_chi_squared(text: str) -> float:
    """
    Calculate the Chi-squared statistic between the observed
    letter distribution and standard English frequencies.

    Only ASCII English letters are considered.

    A lower score indicates a closer match to English
    letter frequencies.

    Raises:
        ValueError: If the text contains no valid English letters.
        TypeError: If text is not a string.
    """
    counts = count_frequencies(text)
    total = sum(counts.values())

    if total == 0:
        raise ValueError("Text must contain at least one English letter.")

    chi_squared = 0.0

    for letter in string.ascii_uppercase:
        observed = counts.get(letter, 0)
        expected = total * ENGLISH_LETTER_FREQUENCIES[letter]

        chi_squared += (
            (observed - expected) ** 2
        ) / expected

    return chi_squared


def frequency_attack_caesar(
    ciphertext: str,
) -> list[tuple[int, str, float]]:
    """
    Rank all possible Caesar decryptions using Chi-squared analysis.

    Returns:
        A list of (key, plaintext, score) tuples sorted by
        ascending Chi-squared score.

    An empty list is returned when no valid English letters
    are present in the ciphertext.
    """
    # Validate input and handle text without English letters.
    letters = _extract_valid_letters(ciphertext)

    if not letters:
        return []

    candidates = []

    # Try all 26 possible Caesar keys.
    for key in range(26):
        plaintext = shift_decrypt(ciphertext, key)

        score = calculate_chi_squared(plaintext)

        candidates.append((key, plaintext, score))

    # The smallest Chi-squared score is ranked first.
    return sorted(
        candidates,
        key=lambda candidate: (candidate[2], candidate[0])
    )


def affine_frequency_attack(
    ciphertext: str,
    top_n: int = 8,
) -> list[tuple[int, int, str, float]]:
    """
    Perform a heuristic frequency-based attack against
    the Affine cipher.

    Candidate keys are derived from mappings between
    frequently occurring ciphertext letters and common
    English letters.

    Results are ranked using Chi-squared scores.

    Returns:
        List of (a, b, plaintext, score) tuples,
        sorted by ascending Chi-squared score.
    """
    if isinstance(top_n, bool) or not isinstance(top_n, int):
        raise TypeError("top_n must be an integer")

    if not 1 <= top_n <= 26:
        raise ValueError("top_n must be between 1 and 26")

    letters = _extract_valid_letters(ciphertext)

    if not letters:
        return []

    # Rank ciphertext letters by observed frequency.
    ciphertext_ranking = rank_frequencies(ciphertext)

    candidate_cipher_letters = [
        letter
        for letter, _ in ciphertext_ranking[:top_n]
    ]

    # Rank English letters by standard frequency.
    english_ranking = sorted(
        ENGLISH_LETTER_FREQUENCIES.items(),
        key=lambda item: (-item[1], item[0]),
    )

    candidate_plain_letters = [
        letter
        for letter, _ in english_ranking[:top_n]
    ]

    candidate_keys = set()

    # Try pairs of distinct ciphertext letters.
    for i, c1_char in enumerate(candidate_cipher_letters):
        for c2_char in candidate_cipher_letters[i + 1:]:
            c1 = ord(c1_char) - ord("A")
            c2 = ord(c2_char) - ord("A")

            # Try pairs of distinct assumed plaintext letters.
            for j, p1_char in enumerate(candidate_plain_letters):
                for p2_char in candidate_plain_letters[j + 1:]:
                    p1 = ord(p1_char) - ord("A")
                    p2 = ord(p2_char) - ord("A")

                    # Consider both possible assignments.
                    for first_p, second_p in (
                        (p1, p2),
                        (p2, p1),
                    ):
                        keys = derive_affine_keys_from_pairs(
                            first_p,
                            c1,
                            second_p,
                            c2,
                        )

                        candidate_keys.update(keys)

    candidates = []

    # Decrypt and score each distinct candidate key.
    for a, b in sorted(candidate_keys):
        plaintext = affine_decrypt(ciphertext, a, b)
        score = calculate_chi_squared(plaintext)

        candidates.append((a, b, plaintext, score))

    return sorted(
        candidates,
        key=lambda item: (item[3], item[0], item[1]),
    )
