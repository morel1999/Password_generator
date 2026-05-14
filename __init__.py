"""Générateur de mots de passe robustes avec cryptographie sécurisée."""

from .password_generator import PasswordGenerator, create_password

__version__ = "1.0.0"
__all__ = ["PasswordGenerator", "create_password"]
