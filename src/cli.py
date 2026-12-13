
"""Command-line interface for Cryptography Toolkit."""

from src.classical.substitution import (
    shift_encrypt,
    shift_decrypt,
    multiplicative_encrypt,
    multiplicative_decrypt,
    affine_encrypt,
    affine_decrypt,
    alphanumeric_shift_encrypt,
    alphanumeric_shift_decrypt,
    alphanumeric_multiplicative_encrypt,
    alphanumeric_multiplicative_decrypt,
    alphanumeric_affine_encrypt,
    alphanumeric_affine_decrypt,
)
from src.classical.vigenere import (
    vigenere_encrypt,
    vigenere_decrypt,
)
from src.classical.autokey import (
    autokey_encrypt,
    autokey_decrypt,
)
from src.classical.hill import (
    hill_encrypt,
    hill_decrypt,
)

from src.classical.transposition import (
    rail_fence_encrypt,
    rail_fence_decrypt,
    columnar_encrypt,
    columnar_decrypt,
    double_columnar_encrypt,
    double_columnar_decrypt,
)

from src.modern.des import (
    encrypt_block as des_encrypt_block,
    decrypt_block as des_decrypt_block,
)

from src.modern.aes import (
    encrypt_block as aes_encrypt_block,
    decrypt_block as aes_decrypt_block,
)

from src.cryptanalysis.frequency import (
    count_frequencies,
    rank_frequencies,
    frequency_attack_caesar,
    affine_frequency_attack,
)
from src.cryptanalysis.kasiski import kasiski_examination

from src.cryptanalysis.brute_force import (
    brute_force_caesar,
    brute_force_affine,
    brute_force_des_reduced,
)
from src.cryptanalysis.hill_attack import hill_brute_force_2x2


def show_main_menu() -> None:
    """Display the main menu."""
    print("\n" + "=" * 50)
    print("          CRYPTOGRAPHY TOOLKIT")
    print("=" * 50)
    print("1. Substitution Ciphers")
    print("2. Transposition Ciphers")
    print("3. Modern Ciphers (DES / AES)")
    print("4. Cryptanalysis")
    print("5. Exit")
    print("=" * 50)


def read_integer(prompt: str) -> int:
    """Read an integer from the user."""
    return int(input(prompt).strip())


def read_matrix() -> list[list[int]]:
    """Read a square matrix from the user.

    Example input:
        3,3;2,5
    """
    raw = input(
        "Enter matrix (rows separated by ';', "
        "elements separated by ','): "
    ).strip()

    matrix = [
        [int(value.strip()) for value in row.split(",")]
        for row in raw.split(";")
    ]

    if not matrix or any(not row for row in matrix):
        raise ValueError("Matrix must not be empty.")

    if any(len(row) != len(matrix) for row in matrix):
        raise ValueError("Matrix must be square.")

    return matrix


def read_permutation(prompt: str) -> list[int]:
    """Read a permutation key from comma-separated integers.

    Example: 3,1,4,2
    """
    raw = input(prompt).strip()

    try:
        return [int(value.strip()) for value in raw.split(",")]
    except ValueError as error:
        raise ValueError(
            "Permutation must contain comma-separated integers."
        ) from error


def show_substitution_menu() -> None:
    """Display available substitution ciphers."""
    print("\n" + "=" * 50)
    print("           SUBSTITUTION CIPHERS")
    print("=" * 50)
    print("1. Shift Cipher")
    print("2. Multiplicative Cipher")
    print("3. Affine Cipher")
    print("4. Vigenere Cipher")
    print("5. Autokey Cipher")
    print("6. Hill Cipher")
    print("7. Alphanumeric Substitution Ciphers (Z36)")
    print("0. Back to Main Menu")
    print("=" * 50)


def process_substitution(choice: str) -> None:
    """Process encryption or decryption for a selected cipher."""
    operation = input(
        "\n1. Encrypt\n"
        "2. Decrypt\n"
        "Select operation: "
    ).strip()

    if operation not in ("1", "2"):
        print("Invalid operation.")
        return

    decrypting = operation == "2"

    if decrypting:
        text = input("Enter ciphertext: ")
    else:
        text = input("Enter plaintext: ")

    if choice == "1":
        key = read_integer("Enter shift key: ")

        function = shift_decrypt if decrypting else shift_encrypt
        result = function(text, key)

    elif choice == "2":
        key = read_integer("Enter multiplicative key: ")

        function = (
            multiplicative_decrypt
            if decrypting
            else multiplicative_encrypt
        )
        result = function(text, key)

    elif choice == "3":
        a = read_integer("Enter key a: ")
        b = read_integer("Enter key b: ")

        function = affine_decrypt if decrypting else affine_encrypt
        result = function(text, a, b)

    elif choice == "4":
        key = input("Enter Vigenere key: ").strip()

        function = vigenere_decrypt if decrypting else vigenere_encrypt
        result = function(text, key)

    elif choice == "5":
        key = input("Enter Autokey seed key: ").strip()

        function = autokey_decrypt if decrypting else autokey_encrypt
        result = function(text, key)

    elif choice == "6":
        matrix = read_matrix()

        if decrypting:
            padding_length = read_integer(
                "Enter padding length (0 if none): "
            )
            result = hill_decrypt(
                text,
                matrix,
                padding_length=padding_length,
            )
        else:
            result, padding_length = hill_encrypt(text, matrix)
            print(f"Padding length: {padding_length}")
    elif choice == "7":
        print("\nAlphanumeric Substitution (Z36)")
        print("1. Shift Cipher")
        print("2. Multiplicative Cipher")
        print("3. Affine Cipher")

        cipher_choice = input("Select cipher (1-3): ").strip()

        if cipher_choice == "1":
            key = read_integer("Enter shift key: ")

            function = (
                alphanumeric_shift_decrypt
                if decrypting
                else alphanumeric_shift_encrypt
            )

            result = function(text, key)

        elif cipher_choice == "2":
            key = read_integer("Enter multiplicative key: ")

            function = (
                alphanumeric_multiplicative_decrypt
                if decrypting
                else alphanumeric_multiplicative_encrypt
            )

            result = function(text, key)

        elif cipher_choice == "3":
            a = read_integer("Enter key a: ")
            b = read_integer("Enter key b: ")

            function = (
                alphanumeric_affine_decrypt
                if decrypting
                else alphanumeric_affine_encrypt
            )

            result = function(text, a, b)

        else:
            print("Invalid Z36 cipher selection.")
            return
    else:
        print("Invalid cipher selection.")
        return

    print("\nResult:", result)


def run_substitution_menu() -> None:
    """Run the substitution cipher submenu."""
    while True:
        show_substitution_menu()

        choice = input("Select a cipher (0-7): ").strip()

        if choice == "0":
            break

        if choice not in ("1", "2", "3", "4", "5", "6", "7"):
            print("Invalid choice. Please select 0-7.")
            continue

        try:
            process_substitution(choice)
        except (TypeError, ValueError) as error:
            print(f"\nError: {error}")


def main() -> None:
    """Main program loop."""
    while True:
        show_main_menu()

        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            run_substitution_menu()

        elif choice == "2":
            run_transposition_menu()

        elif choice == "3":
            run_modern_menu()

        elif choice == "4":
            run_cryptanalysis_menu()

        elif choice == "5":
            print("\nExiting Cryptography Toolkit. Goodbye!")
            break

        else:
            print("\nInvalid choice. Please select 1-5.")


def show_transposition_menu() -> None:
    """Display available transposition ciphers."""
    print("\n" + "=" * 50)
    print("          TRANSPOSITION CIPHERS")
    print("=" * 50)
    print("1. Rail Fence Cipher")
    print("2. Columnar Transposition")
    print("3. Double Columnar Transposition")
    print("0. Back to Main Menu")
    print("=" * 50)


def process_transposition(choice: str) -> None:
    """Process encryption or decryption for a selected cipher."""
    operation = input(
        "\n1. Encrypt\n"
        "2. Decrypt\n"
        "Select operation: "
    ).strip()

    if operation not in ("1", "2"):
        print("Invalid operation.")
        return

    decrypting = operation == "2"

    text = input(
        "Enter ciphertext: " if decrypting
        else "Enter plaintext: "
    )

    if choice == "1":
        rails = read_integer("Enter number of rails: ")

        function = (
            rail_fence_decrypt if decrypting
            else rail_fence_encrypt
        )

        result = function(text, rails)

    elif choice == "2":
        key = read_permutation(
            "Enter permutation key (e.g. 3,1,4,2): "
        )

        function = (
            columnar_decrypt if decrypting
            else columnar_encrypt
        )

        result = function(text, key)

    elif choice == "3":
        key1 = read_permutation(
            "Enter first permutation key: "
        )

        key2 = read_permutation(
            "Enter second permutation key: "
        )

        function = (
            double_columnar_decrypt if decrypting
            else double_columnar_encrypt
        )

        result = function(text, key1, key2)

    else:
        print("Invalid cipher selection.")
        return

    print("\nResult:", result)


def run_transposition_menu() -> None:
    """Run the transposition cipher submenu."""
    while True:
        show_transposition_menu()

        choice = input("Select a cipher (0-3): ").strip()

        if choice == "0":
            break

        if choice not in ("1", "2", "3"):
            print("Invalid choice. Please select 0-3.")
            continue

        try:
            process_transposition(choice)
        except (TypeError, ValueError) as error:
            print(f"\nError: {error}")


def read_hex_bytes(prompt: str, expected_length: int) -> bytes:
    """Read a hexadecimal string with an exact byte length."""
    raw = input(prompt).strip().replace(" ", "")

    try:
        data = bytes.fromhex(raw)
    except ValueError as error:
        raise ValueError(
            "Input must be a valid hexadecimal string."
        ) from error

    if len(data) != expected_length:
        raise ValueError(
            f"Input must contain exactly {expected_length} bytes "
            f"({expected_length * 2} hexadecimal characters)."
        )

    return data


def show_modern_menu() -> None:
    """Display available modern ciphers."""
    print("\n" + "=" * 50)
    print("             MODERN CIPHERS")
    print("=" * 50)
    print("1. DES")
    print("2. AES-128")
    print("0. Back to Main Menu")
    print("=" * 50)


def process_modern_cipher(choice: str) -> None:
    """Process encryption or decryption using DES or AES."""
    operation = input(
        "\n1. Encrypt\n"
        "2. Decrypt\n"
        "Select operation: "
    ).strip()

    if operation not in ("1", "2"):
        print("Invalid operation.")
        return

    decrypting = operation == "2"

    if choice == "1":
        algorithm = "DES"
        block_size = 8
    elif choice == "2":
        algorithm = "AES-128"
        block_size = 16
    else:
        print("Invalid cipher selection.")
        return

    key = read_hex_bytes(
        f"Enter {algorithm} key (hex): ",
        block_size,
    )

    data = read_hex_bytes(
        "Enter ciphertext (hex): " if decrypting
        else "Enter plaintext (hex): ",
        block_size,
    )

    if choice == "1":
        # DES uses 64-bit integers.
        key_value = int.from_bytes(key, byteorder="big")
        data_value = int.from_bytes(data, byteorder="big")

        function = (
            des_decrypt_block if decrypting
            else des_encrypt_block
        )

        result_value = function(data_value, key_value)

        result = result_value.to_bytes(
            block_size,
            byteorder="big",
        )

    else:
        # AES-128 uses 16-byte blocks and keys.
        function = (
            aes_decrypt_block if decrypting
            else aes_encrypt_block
        )

        result = function(data, key)

    print("\nResult (hex):", result.hex().upper())


def run_modern_menu() -> None:
    """Run the modern cipher submenu."""
    while True:
        show_modern_menu()

        choice = input("Select a cipher (0-2): ").strip()

        if choice == "0":
            break

        if choice not in ("1", "2"):
            print("Invalid choice. Please select 0-2.")
            continue

        try:
            process_modern_cipher(choice)
        except (TypeError, ValueError) as error:
            print(f"\nError: {error}")


def show_cryptanalysis_menu() -> None:
    """Display available cryptanalysis techniques."""
    print("\n" + "=" * 50)
    print("             CRYPTANALYSIS")
    print("=" * 50)
    print("1. Brute Force Caesar Cipher")
    print("2. Brute Force Affine Cipher")
    print("3. Frequency Analysis")
    print("4. Kasiski Examination")
    print("5. Reduced-round DES Brute Force")
    print("6. Affine Frequency Attack")
    print("7. Hill Cipher Brute Force (2x2)")
    print("0. Back to Main Menu")
    print("=" * 50)


def process_brute_force(choice: str) -> None:
    """Perform brute-force attacks against classical ciphers."""
    ciphertext = input("Enter ciphertext: ")

    if choice == "1":
        candidates = brute_force_caesar(ciphertext)

        print("\nCaesar Brute Force Results")
        print("-" * 50)

        for key, plaintext in candidates:
            print(f"Key = {key:2d} | Plaintext = {plaintext}")

    elif choice == "2":
        candidates = brute_force_affine(ciphertext)

        print("\nAffine Brute Force Results")
        print("-" * 50)

        for a, b, plaintext in candidates:
            print(
                f"a = {a:2d}, b = {b:2d} "
                f"| Plaintext = {plaintext}"
            )

    else:
        print("Invalid cryptanalysis selection.")


def run_cryptanalysis_menu() -> None:
    """Run the cryptanalysis submenu."""
    while True:
        show_cryptanalysis_menu()

        choice = input("Select an option (0-7): ").strip()

        if choice == "0":
            break

        if choice == "3":
            try:
                process_frequency_analysis()
            except (TypeError, ValueError) as error:
                print(f"\nError: {error}")
            continue

        if choice == "4":
            try:
                process_kasiski_examination()
            except (TypeError, ValueError) as error:
                print(f"\nError: {error}")
            continue

        if choice == "5":
            try:
                process_des_brute_force()
            except (TypeError, ValueError) as error:
                print(f"\nError: {error}")
            continue

        if choice == "6":
            try:
                process_affine_frequency_attack()
            except (TypeError, ValueError) as error:
                print(f"\nError: {error}")
            continue
        if choice == "7":
            try:
                process_hill_brute_force()
            except (TypeError, ValueError) as error:
                print(f"\nError: {error}")
            continue

        if choice not in ("1", "2"):
            print("Invalid choice. Please select 0-7.")
            continue

        try:
            process_brute_force(choice)
        except (TypeError, ValueError) as error:
            print(f"\nError: {error}")


def process_frequency_analysis() -> None:
    """Analyze letter frequencies and rank Caesar decryptions."""
    ciphertext = input("Enter ciphertext: ")

    counts = count_frequencies(ciphertext)
    ranked = rank_frequencies(ciphertext)

    if not ranked:
        print("\nNo valid English letters found.")
        return

    total = sum(counts.values())

    print("\nFrequency Analysis Results")
    print("-" * 50)
    print(f"Total valid letters: {total}")
    print("-" * 50)
    print(f"{'Letter':<10}{'Count':<10}{'Frequency':<15}")
    print("-" * 50)

    for letter, frequency in ranked:
        count = counts[letter]
        percentage = frequency * 100

        print(
            f"{letter:<10}{count:<10}"
            f"{percentage:.2f}%"
        )

    print("-" * 50)
    print("Letters ranked from highest to lowest frequency:")
    print(" > ".join(letter for letter, _ in ranked))

    # Rank possible Caesar decryptions using Chi-squared analysis.
    candidates = frequency_attack_caesar(ciphertext)

    print("\nCaesar Frequency Attack Results")
    print("=" * 60)
    print("Top 5 candidate decryptions:")
    print("-" * 60)
    print(
        f"{'Rank':<8}{'Key':<8}"
        f"{'Chi-squared':<18}Plaintext"
    )
    print("-" * 60)

    for rank, (key, plaintext, score) in enumerate(
        candidates[:5],
        start=1,
    ):
        print(
            f"{rank:<8}{key:<8}"
            f"{score:<18.4f}{plaintext}"
        )

    print("-" * 60)
    print(
        "The lowest Chi-squared score is the most likely "
        "English plaintext candidate."
    )


def process_affine_frequency_attack() -> None:
    """Perform a frequency-based attack against the Affine cipher."""
    ciphertext = input("Enter ciphertext: ")

    raw_top_n = input(
        "Enter number of frequency candidates (1-26, default 8): "
    ).strip()

    top_n = 8 if not raw_top_n else int(raw_top_n)

    candidates = affine_frequency_attack(
        ciphertext,
        top_n=top_n,
    )

    print("\nAffine Frequency Attack Results")
    print("=" * 60)

    if not candidates:
        print("No valid English letters found.")
        return

    print(f"Number of candidate keys: {len(candidates)}")
    print("-" * 60)

    for index, (a, b, plaintext, score) in enumerate(
        candidates[:10],
        start=1,
    ):
        print(f"Candidate #{index}")
        print(f"Key: a = {a}, b = {b}")
        print(f"Chi-squared: {score:.4f}")
        print(f"Plaintext: {plaintext}")
        print("-" * 60)

    print(
        "Note: The first candidate is only the statistically "
        "most likely result, not a guaranteed plaintext."
    )


def process_hill_brute_force() -> None:
    """Perform brute-force attack against a 2x2 Hill cipher."""

    ciphertext = input("Enter Hill ciphertext: ")

    raw_top_n = input(
        "Enter number of candidates to display (1-100, default 10): "
    ).strip()

    top_n = 10 if not raw_top_n else int(raw_top_n)

    if not 1 <= top_n <= 100:
        raise ValueError(
            "Number of candidates must be between 1 and 100."
        )

    print("\nHill Cipher Brute Force Attack")
    print("=" * 60)
    print("Key size: 2x2")
    print("Searching all invertible matrices modulo 26...")
    print("Number of valid keys: 157,248")

    candidates = hill_brute_force_2x2(
        ciphertext,
        top_n=top_n,
    )

    if not candidates:
        print("No valid English letters found.")
        return

    print("\nBrute Force Results")
    print("=" * 60)

    for index, (key, plaintext, score) in enumerate(
        candidates,
        start=1,
    ):
        print(f"Candidate #{index}")
        print(f"Key matrix: {key}")
        print(f"Chi-squared: {score:.4f}")
        print(f"Plaintext: {plaintext}")
        print("-" * 60)

    print(
        "Note: Candidates are ranked statistically. "
        "The first result is not guaranteed to be the correct plaintext."
    )


def process_kasiski_examination() -> None:
    """Perform Kasiski examination on a ciphertext."""
    ciphertext = input("Enter ciphertext: ")

    n = read_integer("Enter n-gram length: ")
    min_key_length = read_integer(
        "Enter minimum key length: "
    )
    max_key_length = read_integer(
        "Enter maximum key length: "
    )

    result = kasiski_examination(
        ciphertext,
        n=n,
        min_key_length=min_key_length,
        max_key_length=max_key_length,
    )

    print("\nKasiski Examination Results")
    print("=" * 60)

    print("\n1. Repeated N-grams")
    print("-" * 60)

    if not result["repeated_ngrams"]:
        print("No repeated n-grams found.")
    else:
        for ngram, positions in result["repeated_ngrams"].items():
            print(f"{ngram}: positions = {positions}")

    print("\n2. Distances")
    print("-" * 60)

    if not result["distances"]:
        print("No distances available.")
    else:
        for ngram, distances in result["distances"].items():
            print(f"{ngram}: {distances}")

    print("\n3. GCD Values")
    print("-" * 60)

    if not result["gcds"]:
        print("No GCD values available.")
    else:
        for ngram, value in result["gcds"].items():
            print(f"{ngram}: GCD = {value}")

    print("\n4. Key Length Candidates")
    print("-" * 60)

    if not result["candidates"]:
        print("No potential key lengths found.")
    else:
        print(f"{'Key Length':<20}{'Score':<10}")
        print("-" * 30)

        for key_length, score in result["candidates"]:
            print(f"{key_length:<20}{score:<10}")

        print("\nMost promising key length:",
              result["candidates"][0][0])

    print("=" * 60)


def process_des_brute_force() -> None:
    """Perform brute force against reduced-round DES."""

    plaintext_bytes = read_hex_bytes(
        "Enter plaintext (16 hex characters): ",
        8,
    )

    ciphertext_bytes = read_hex_bytes(
        "Enter ciphertext (16 hex characters): ",
        8,
    )

    rounds = read_integer("Enter number of DES rounds (1-16): ")
    key_bits = read_integer(
        "Enter number of effective key bits to search (1-56): "
    )

    if not 1 <= rounds <= 16:
        raise ValueError("Number of rounds must be between 1 and 16.")

    if not 1 <= key_bits <= 56:
        raise ValueError("Key bits must be between 1 and 56.")

    print("\nReduced-round DES Brute Force")
    print("=" * 60)
    print(f"Number of rounds: {rounds}")
    print(f"Key bits searched: {key_bits}")
    print(f"Number of candidates to test: {1 << key_bits:,}")

    candidates = brute_force_des_reduced(
        int.from_bytes(plaintext_bytes, byteorder="big"),
        int.from_bytes(ciphertext_bytes, byteorder="big"),
        rounds,
        key_bits,
    )

    print("\nBrute Force Results")
    print("-" * 60)

    if not candidates:
        print("No matching key found in the searched keyspace.")
        return

    print(f"Number of matching keys: {len(candidates)}")

    for effective_key, des_key in candidates:
        print(f"Effective key (56-bit): {effective_key:014X}")
        print(f"DES key (64-bit):      {des_key:016X}")
        print("-" * 60)


if __name__ == "__main__":
    main()
