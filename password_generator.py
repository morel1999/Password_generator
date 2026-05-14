import secrets
import string
from typing import Optional


class PasswordGenerator:
    """Générateur de mots de passe robustes avec cryptographie sécurisée."""

    def __init__(
        self,
        length: int = 16,
        use_uppercase: bool = True,
        use_lowercase: bool = True,
        use_digits: bool = True,
        use_special: bool = True,
        exclude_ambiguous: bool = False,
    ):
        """
        Initialise le générateur de mots de passe.

        Args:
            length: Longueur du mot de passe (min 4)
            use_uppercase: Inclure les majuscules
            use_lowercase: Inclure les minuscules
            use_digits: Inclure les chiffres
            use_special: Inclure les caractères spéciaux
            exclude_ambiguous: Exclure les caractères ambigus (0, O, l, 1, I)
        """
        if length < 4:
            raise ValueError("La longueur du mot de passe doit être au minimum 4")

        if not any([use_uppercase, use_lowercase, use_digits, use_special]):
            raise ValueError("Au moins un type de caractère doit être sélectionné")

        self.length = length
        self.use_uppercase = use_uppercase
        self.use_lowercase = use_lowercase
        self.use_digits = use_digits
        self.use_special = use_special
        self.exclude_ambiguous = exclude_ambiguous

    def _build_charset(self) -> str:
        """Construit l'ensemble des caractères disponibles."""
        charset = ""

        if self.use_uppercase:
            charset += string.ascii_uppercase
        if self.use_lowercase:
            charset += string.ascii_lowercase
        if self.use_digits:
            charset += string.digits
        if self.use_special:
            charset += string.punctuation

        if self.exclude_ambiguous:
            ambiguous = "0Ol1I"
            charset = "".join(c for c in charset if c not in ambiguous)

        return charset

    def generate(self) -> str:
        """Génère un mot de passe robuste."""
        charset = self._build_charset()

        if not charset:
            raise ValueError("Aucun caractère disponible pour générer le mot de passe")

        # Utiliser secrets pour la cryptographie sécurisée
        password = "".join(secrets.choice(charset) for _ in range(self.length))
        return password

    def generate_multiple(self, count: int = 1) -> list[str]:
        """Génère plusieurs mots de passe."""
        if count < 1:
            raise ValueError("Le nombre de mots de passe doit être au minimum 1")

        return [self.generate() for _ in range(count)]


def create_password(
    length: int = 16,
    use_uppercase: bool = True,
    use_lowercase: bool = True,
    use_digits: bool = True,
    use_special: bool = True,
    exclude_ambiguous: bool = False,
) -> str:
    """Fonction de commodité pour générer un mot de passe unique."""
    generator = PasswordGenerator(
        length=length,
        use_uppercase=use_uppercase,
        use_lowercase=use_lowercase,
        use_digits=use_digits,
        use_special=use_special,
        exclude_ambiguous=exclude_ambiguous,
    )
    return generator.generate()
