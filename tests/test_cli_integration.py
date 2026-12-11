
import builtins

from src.cli import (
    process_des_brute_force,
    run_cryptanalysis_menu,
)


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
