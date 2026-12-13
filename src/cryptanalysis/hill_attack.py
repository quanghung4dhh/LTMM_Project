
"""Brute-force cryptanalysis for 2x2 Hill ciphers."""

import heapq

from src.classical.hill import hill_decrypt
from src.cryptanalysis.frequency import (
    calculate_chi_squared,
    count_frequencies,
)
from src.mathematics.modular import gcd


MODULUS = 26
VALID_2X2_KEY_COUNT = 157_248


def hill_brute_force_2x2(
    ciphertext: str,
    top_n: int = 10,
) -> list[tuple[list[list[int]], str, float]]:
    """Try every invertible 2x2 Hill key and rank plaintext candidates.

    Args:
        ciphertext: Hill ciphertext encrypted with a 2x2 key.
        top_n: Maximum number of candidates to return.

    Returns:
        A list of (key_matrix, plaintext, chi_squared_score) tuples,
        sorted by ascending Chi-squared score.

    Raises:
        TypeError: If ciphertext or top_n has an invalid type.
        ValueError: If top_n is out of range or the letter count
            is not divisible by 2.
    """
    if not isinstance(ciphertext, str):
        raise TypeError("ciphertext must be a string")

    if isinstance(top_n, bool) or not isinstance(top_n, int):
        raise TypeError("top_n must be an integer")

    if not 1 <= top_n <= VALID_2X2_KEY_COUNT:
        raise ValueError(
            f"top_n must be between 1 and {VALID_2X2_KEY_COUNT}"
        )

    # Ignore punctuation, digits and non-English characters
    # when checking whether there is text to analyze.
    if not count_frequencies(ciphertext):
        return []

    letter_count = sum(count_frequencies(ciphertext).values())

    if letter_count % 2 != 0:
        raise ValueError(
            "The number of English letters must be divisible by 2 "
            "for a 2x2 Hill cipher"
        )

    # Keep only the best top_n candidates in a min-heap.
    # Negative scores make the worst retained candidate
    # (the highest Chi-squared score) the heap root.
    best_candidates = []

    # Enumerate all 26^4 possible 2x2 matrices.
    for a in range(MODULUS):
        for b in range(MODULUS):
            for c in range(MODULUS):
                for d in range(MODULUS):
                    determinant = (a * d - b * c) % MODULUS

                    # A Hill key is valid only if its determinant
                    # has a multiplicative inverse modulo 26.
                    if gcd(determinant, MODULUS) != 1:
                        continue

                    key_matrix = [
                        [a, b],
                        [c, d],
                    ]

                    # Decrypt with the candidate key.
                    plaintext = hill_decrypt(
                        ciphertext,
                        key_matrix,
                    )

                    # Rank the plaintext using English frequencies.
                    score = calculate_chi_squared(plaintext)

                    candidate = (
                        -score,
                        a,
                        b,
                        c,
                        d,
                        plaintext,
                    )

                    if len(best_candidates) < top_n:
                        heapq.heappush(best_candidates, candidate)
                    elif candidate > best_candidates[0]:
                        heapq.heapreplace(best_candidates, candidate)

    # Convert the heap into ascending Chi-squared order.
    ranked = sorted(
        best_candidates,
        key=lambda item: (-item[0], item[1], item[2], item[3], item[4]),
    )

    return [
        (
            [[a, b], [c, d]],
            plaintext,
            -negative_score,
        )
        for negative_score, a, b, c, d, plaintext in ranked
    ]
