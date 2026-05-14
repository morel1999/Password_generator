# 🔐 Générateur de Mots de Passe Robuste

Un générateur de mots de passe sécurisé en Python avec des bonnes pratiques de cryptographie.

## Caractéristiques

✅ **Cryptographie sécurisée** - Utilise le module `secrets` (cryptographically strong)  
✅ **Configuration flexible** - Choix des caractères et de la longueur  
✅ **Valeurs par défaut robustes** - 16 caractères avec tous les types  
✅ **Interface simple** - CLI intuitive avec argparse  
✅ **Exclure les ambigus** - Option pour ignorer 0/O, l/1/I  

## Installation

```bash
# Pas de dépendances externes requises - utilise la stdlib Python
python --version  # Python 3.9+
```

## Utilisation

### CLI (Interface en ligne de commande)

```bash
# Utiliser les paramètres par défaut (16 caractères, tous les types)
python cli.py

# Générer un mot de passe de 20 caractères
python cli.py -l 20

# Générer 5 mots de passe
python cli.py -n 5

# Sans caractères spéciaux
python cli.py --no-special

# Exclure les caractères ambigus
python cli.py --exclude-ambiguous

# Combinaison: 25 caractères, 3 mots de passe, pas de chiffres
python cli.py -l 25 -n 3 --no-digits
```

### Module Python

```python
from password_generator import PasswordGenerator, create_password

# Utiliser la fonction simple avec les défauts
password = create_password()
print(password)  # Ex: "K9x@pL2mQ#vRsT4wU"

# Configuration personnalisée
generator = PasswordGenerator(
    length=20,
    use_uppercase=True,
    use_lowercase=True,
    use_digits=True,
    use_special=True,
    exclude_ambiguous=False
)

# Un seul mot de passe
pwd = generator.generate()

# Plusieurs mots de passe
passwords = generator.generate_multiple(5)
for pwd in passwords:
    print(pwd)
```

## Options CLI

| Option | Description | Défaut |
|--------|-------------|--------|
| `-l, --length` | Longueur du mot de passe | 16 |
| `-n, --number` | Nombre de mots de passe | 1 |
| `--no-uppercase` | Exclure les majuscules | Inclus |
| `--no-lowercase` | Exclure les minuscules | Inclus |
| `--no-digits` | Exclure les chiffres | Inclus |
| `--no-special` | Exclure les caractères spéciaux | Inclus |
| `--exclude-ambiguous` | Exclure 0,O,l,1,I | Inclus |

## Sécurité

- ✅ Utilise `secrets` (cryptographically secure) au lieu de `random`
- ✅ Aucune dépendance externe
- ✅ Validation stricte des entrées
- ✅ Longueur minimale de 4 caractères
- ✅ Au moins un type de caractère requis

## Exemple d'utilisation

```bash
$ python cli.py -l 24 -n 3 --exclude-ambiguous

==================================================
🔐 Mots de passe générés:
==================================================
1. k7#mQvPr$wXy2Z@bCdEfG9h
2. A8$nRsT!uVwXyZ3cDeFgH4i
3. jK%lMnO5p!qRsTu6vWxYzA7b
==================================================
```

## Tests

Vous pouvez tester avec :

```bash
python cli.py              # Test simple
python cli.py -l 50 -n 10  # Test avancé
```

## Améliorations possibles

- Vérifier la force du mot de passe (entropie)
- Exporter les mots de passe dans un fichier
- Interface graphique (Tkinter)
- Intégration avec un gestionnaire de mots de passe
