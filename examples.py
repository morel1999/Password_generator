#!/usr/bin/env python3
"""Exemples d'utilisation du générateur de mots de passe."""

from password_generator import PasswordGenerator, create_password


def example_simple():
    """Utilisation simple avec les défauts."""
    print("=== Exemple 1: Utilisation simple ===")
    pwd = create_password()
    print(f"Mot de passe: {pwd}\n")


def example_custom_length():
    """Générer un mot de passe plus long."""
    print("=== Exemple 2: Mot de passe de 24 caractères ===")
    pwd = create_password(length=24)
    print(f"Mot de passe: {pwd}\n")


def example_multiple():
    """Générer plusieurs mots de passe."""
    print("=== Exemple 3: Générer 5 mots de passe ===")
    gen = PasswordGenerator(length=16)
    passwords = gen.generate_multiple(5)
    for i, pwd in enumerate(passwords, 1):
        print(f"{i}. {pwd}")
    print()


def example_no_special():
    """Sans caractères spéciaux."""
    print("=== Exemple 4: Sans caractères spéciaux ===")
    pwd = create_password(use_special=False)
    print(f"Mot de passe: {pwd}\n")


def example_alphanumeric():
    """Uniquement alphanumériques."""
    print("=== Exemple 5: Alphanumérique seulement ===")
    pwd = create_password(use_special=False)
    print(f"Mot de passe: {pwd}\n")


def example_exclude_ambiguous():
    """Exclure les caractères ambigus."""
    print("=== Exemple 6: Exclure les caractères ambigus (0,O,l,1,I) ===")
    gen = PasswordGenerator(length=20, exclude_ambiguous=True)
    pwd = gen.generate()
    print(f"Mot de passe: {pwd}\n")


def example_digits_only():
    """Uniquement des chiffres (PIN)."""
    print("=== Exemple 7: Code PIN (chiffres seulement) ===")
    pwd = create_password(
        length=8,
        use_uppercase=False,
        use_lowercase=False,
        use_digits=True,
        use_special=False,
    )
    print(f"PIN: {pwd}\n")


def example_uppercase_only():
    """Uniquement majuscules."""
    print("=== Exemple 8: Majuscules seulement ===")
    pwd = create_password(
        length=12,
        use_uppercase=True,
        use_lowercase=False,
        use_digits=False,
        use_special=False,
    )
    print(f"Mot de passe: {pwd}\n")


if __name__ == "__main__":
    print("\n" + "=" * 50)
    print("Exemples d'utilisation du generateur")
    print("=" * 50 + "\n")

    example_simple()
    example_custom_length()
    example_multiple()
    example_no_special()
    example_alphanumeric()
    example_exclude_ambiguous()
    example_digits_only()
    example_uppercase_only()
