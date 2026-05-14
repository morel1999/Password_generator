#!/usr/bin/env python3
"""Tests pour le générateur de mots de passe."""

import re
import string
from password_generator import PasswordGenerator, create_password


def test_default_generation():
    """Test la génération avec les paramètres par défaut."""
    pwd = create_password()
    assert len(pwd) == 16, f"Expected length 16, got {len(pwd)}"
    assert any(c.isupper() for c in pwd), "Should contain uppercase"
    assert any(c.islower() for c in pwd), "Should contain lowercase"
    assert any(c.isdigit() for c in pwd), "Should contain digits"
    assert any(c in string.punctuation for c in pwd), "Should contain special chars"
    print("[OK] Test generation par defaut reussi")


def test_custom_length():
    """Test la génération avec une longueur personnalisée."""
    for length in [4, 10, 32, 128]:
        pwd = create_password(length=length)
        assert len(pwd) == length, f"Expected length {length}, got {len(pwd)}"
    print("[OK] Test longueur personnalisee reussi")


def test_character_types():
    """Test les différents types de caractères."""
    # Seulement majuscules
    gen = PasswordGenerator(
        length=10, use_uppercase=True, use_lowercase=False, use_digits=False, use_special=False
    )
    pwd = gen.generate()
    assert pwd == pwd.upper(), "Should be only uppercase"

    # Seulement minuscules
    gen = PasswordGenerator(
        length=10, use_uppercase=False, use_lowercase=True, use_digits=False, use_special=False
    )
    pwd = gen.generate()
    assert pwd == pwd.lower(), "Should be only lowercase"

    # Seulement chiffres
    gen = PasswordGenerator(
        length=10, use_uppercase=False, use_lowercase=False, use_digits=True, use_special=False
    )
    pwd = gen.generate()
    assert pwd.isdigit(), "Should be only digits"

    print("[OK] Test types de caracteres reussi")


def test_exclude_ambiguous():
    """Test l'exclusion des caractères ambigus."""
    gen = PasswordGenerator(length=100, exclude_ambiguous=True)
    passwords = gen.generate_multiple(10)

    ambiguous = set("0Ol1I")
    for pwd in passwords:
        for char in pwd:
            assert char not in ambiguous, f"Found ambiguous char '{char}' in {pwd}"

    print("[OK] Test exclusion des ambigus reussi")


def test_multiple_generation():
    """Test la génération multiple."""
    gen = PasswordGenerator()
    passwords = gen.generate_multiple(5)
    assert len(passwords) == 5, "Should generate 5 passwords"
    assert len(set(passwords)) == 5, "All passwords should be different"
    print("[OK] Test generation multiple reussi")


def test_randomness():
    """Test que les mots de passe générés sont différents."""
    passwords = [create_password() for _ in range(100)]
    unique = len(set(passwords))
    assert unique == 100, f"Generated {unique}/100 unique passwords"
    print("[OK] Test aléatorité réussi")


def test_error_handling():
    """Test la gestion des erreurs."""
    try:
        PasswordGenerator(length=2)  # Trop court
        assert False, "Should raise ValueError for short length"
    except ValueError:
        pass

    try:
        PasswordGenerator(
            use_uppercase=False,
            use_lowercase=False,
            use_digits=False,
            use_special=False,
        )  # Aucun caractère
        assert False, "Should raise ValueError for no character types"
    except ValueError:
        pass

    print("[OK] Test gestion des erreurs reussi")


if __name__ == "__main__":
    print("\n--- Execution des tests ---\n")
    test_default_generation()
    test_custom_length()
    test_character_types()
    test_exclude_ambiguous()
    test_multiple_generation()
    test_randomness()
    test_error_handling()
    print("\n--- Tous les tests reussis! ---\n")
