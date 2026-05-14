#!/usr/bin/env python3
import argparse
from password_generator import PasswordGenerator


def main():
    parser = argparse.ArgumentParser(
        description="Générateur de mots de passe robustes",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemples:
  # Utiliser les paramètres par défaut (16 caractères, tous les types)
  python cli.py

  # Générer 5 mots de passe de 20 caractères
  python cli.py -n 5 -l 20

  # Sans caractères spéciaux
  python cli.py --no-special

  # Exclure les caractères ambigus
  python cli.py --exclude-ambiguous
        """,
    )

    parser.add_argument(
        "-l",
        "--length",
        type=int,
        default=16,
        help="Longueur du mot de passe (défaut: 16)",
        metavar="N",
    )

    parser.add_argument(
        "-n",
        "--number",
        type=int,
        default=1,
        help="Nombre de mots de passe à générer (défaut: 1)",
        metavar="N",
    )

    parser.add_argument(
        "--no-uppercase",
        action="store_true",
        help="Exclure les majuscules",
    )

    parser.add_argument(
        "--no-lowercase",
        action="store_true",
        help="Exclure les minuscules",
    )

    parser.add_argument(
        "--no-digits",
        action="store_true",
        help="Exclure les chiffres",
    )

    parser.add_argument(
        "--no-special",
        action="store_true",
        help="Exclure les caractères spéciaux",
    )

    parser.add_argument(
        "--exclude-ambiguous",
        action="store_true",
        help="Exclure les caractères ambigus (0, O, l, 1, I)",
    )

    args = parser.parse_args()

    # Validation
    if args.length < 4:
        parser.error("La longueur doit être au minimum 4")

    # Vérifier qu'au moins un type de caractère est sélectionné
    if (
        args.no_uppercase
        and args.no_lowercase
        and args.no_digits
        and args.no_special
    ):
        parser.error(
            "Au moins un type de caractère doit être sélectionné"
        )

    try:
        generator = PasswordGenerator(
            length=args.length,
            use_uppercase=not args.no_uppercase,
            use_lowercase=not args.no_lowercase,
            use_digits=not args.no_digits,
            use_special=not args.no_special,
            exclude_ambiguous=args.exclude_ambiguous,
        )

        passwords = generator.generate_multiple(args.number)

        print("\n" + "=" * 50)
        print("= Mots de passe generes:")
        print("=" * 50)

        for i, password in enumerate(passwords, 1):
            if args.number > 1:
                print(f"{i}. {password}")
            else:
                print(password)

        print("=" * 50 + "\n")

    except ValueError as e:
        parser.error(str(e))


if __name__ == "__main__":
    main()
