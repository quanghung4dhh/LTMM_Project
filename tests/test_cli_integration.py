
import builtins

from src.cli import (
    process_des_brute_force,
    run_cryptanalysis_menu,
)

from src.cli import process_affine_frequency_attack


def test_des_brute_force_cli(monkeypatch, capsys):
    """Test DES brute force through the CLI handler."""

    inputs = iter([
        "0123456789ABCDEF",
        "D4E6D81E5F80427C",
        "4",
        "8",
    ])

    monkeypatch.setattr(
        builtins,
        "input",
        lambda prompt="": next(inputs),
    )

    process_des_brute_force()

    output = capsys.readouterr().out

    assert "A5000000000000" in output
    assert "8000800000800080" in output
    assert "Reduced-round DES Brute Force" in output


def test_cryptanalysis_menu_dispatches_des(monkeypatch, capsys):
    """Test that menu option 5 invokes DES brute force."""

    inputs = iter([
        "5",
        "0123456789ABCDEF",
        "D4E6D81E5F80427C",
        "4",
        "8",
        "0",
    ])

    monkeypatch.setattr(
        builtins,
        "input",
        lambda prompt="": next(inputs),
    )

    run_cryptanalysis_menu()

    output = capsys.readouterr().out

    assert "Reduced-round DES Brute Force" in output
    assert "A5000000000000" in output


def test_aes_encryption_cli(monkeypatch, capsys):
    """Test AES-128 encryption through the CLI handler."""

    inputs = iter([
        "1",
        "000102030405060708090A0B0C0D0E0F",
        "00112233445566778899AABBCCDDEEFF",
    ])

    monkeypatch.setattr(
        builtins,
        "input",
        lambda prompt="": next(inputs),
    )

    from src.cli import process_modern_cipher

    process_modern_cipher("2")

    output = capsys.readouterr().out

    assert "69C4E0D86A7B0430D8CDB78070B4C55A" in output


def test_vigenere_encryption_cli(monkeypatch, capsys):
    """Test Vigenere encryption through the CLI handler."""

    inputs = iter([
        "1",
        "ATTACKATDAWN",
        "LEMON",
    ])

    monkeypatch.setattr(
        builtins,
        "input",
        lambda prompt="": next(inputs),
    )

    from src.cli import process_substitution

    process_substitution("4")

    output = capsys.readouterr().out

    assert "LXFOPVEFRNHR" in output


def test_main_exit(monkeypatch, capsys):
    """Test exiting the application from the main menu."""

    inputs = iter(["5"])

    monkeypatch.setattr(
        builtins,
        "input",
        lambda prompt="": next(inputs),
    )

    from src.cli import main

    main()

    output = capsys.readouterr().out

    assert "CRYPTOGRAPHY TOOLKIT" in output
    assert "Exiting Cryptography Toolkit. Goodbye!" in output


def test_frequency_attack_cli(monkeypatch, capsys):
    """Test Caesar frequency attack through the CLI."""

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

    inputs = iter([
        "3",
        ciphertext,
        "0",
    ])

    monkeypatch.setattr(
        builtins,
        "input",
        lambda prompt="": next(inputs),
    )

    run_cryptanalysis_menu()

    output = capsys.readouterr().out

    assert "Caesar Frequency Attack Results" in output
    assert "Top 5 candidate decryptions" in output
    assert "THE QUICK BROWN FOX" in output


def test_affine_frequency_attack_cli(monkeypatch, capsys):
    """Test Affine frequency attack through the CLI."""

    from src.classical.substitution import affine_encrypt

    plaintext = (
        "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG "
        "AND THIS IS A LONG ENGLISH SENTENCE CONTAINING "
        "MANY COMMON LETTERS FOR FREQUENCY ANALYSIS"
    )

    ciphertext = affine_encrypt(plaintext, 5, 8)

    inputs = iter([
        ciphertext,
        "26",
    ])

    monkeypatch.setattr(
        builtins,
        "input",
        lambda prompt="": next(inputs),
    )

    process_affine_frequency_attack()

    output = capsys.readouterr().out

    assert "Affine Frequency Attack Results" in output
    assert "Number of candidate keys" in output
    assert "Chi-squared" in output


def test_cryptanalysis_menu_dispatches_affine_frequency_attack(
    monkeypatch,
    capsys,
):
    """Test that menu option 6 invokes Affine Frequency Attack."""

    from src.classical.substitution import affine_encrypt

    plaintext = (
        "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG "
        "AND THIS IS A LONG ENGLISH SENTENCE CONTAINING "
        "MANY COMMON LETTERS FOR FREQUENCY ANALYSIS"
    )

    ciphertext = affine_encrypt(plaintext, 5, 8)

    inputs = iter([
        "6",
        ciphertext,
        "26",
        "0",
    ])

    monkeypatch.setattr(
        builtins,
        "input",
        lambda prompt="": next(inputs),
    )

    run_cryptanalysis_menu()

    output = capsys.readouterr().out

    assert "Affine Frequency Attack" in output
    assert "Number of candidate keys" in output
    assert "Chi-squared" in output


def test_hill_brute_force_cli(monkeypatch, capsys):
    """Test Hill brute-force CLI handler."""

    from src import cli

    def fake_attack(ciphertext, top_n=10):
        assert ciphertext == "HIAT"
        assert top_n == 3

        return [
            ([[3, 3], [2, 5]], "HELP", 12.5),
            ([[1, 0], [0, 1]], "HIAT", 20.0),
        ]

    monkeypatch.setattr(
        cli,
        "hill_brute_force_2x2",
        fake_attack,
    )

    inputs = iter(["HIAT", "3"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt="": next(inputs),
    )

    cli.process_hill_brute_force()

    output = capsys.readouterr().out

    assert "Hill Cipher Brute Force Attack" in output
    assert "Key matrix: [[3, 3], [2, 5]]" in output
    assert "Plaintext: HELP" in output


def test_cryptanalysis_menu_dispatches_hill_attack(
    monkeypatch,
    capsys,
):
    """Test that menu option 7 invokes Hill brute force."""

    from src import cli

    def fake_process():
        print("Hill attack handler called")

    monkeypatch.setattr(
        cli,
        "process_hill_brute_force",
        fake_process,
    )

    inputs = iter(["7", "0"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt="": next(inputs),
    )

    cli.run_cryptanalysis_menu()

    output = capsys.readouterr().out

    assert "7. Hill Cipher Brute Force (2x2)" in output
    assert "Hill attack handler called" in output
