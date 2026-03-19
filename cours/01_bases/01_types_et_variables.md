# 01 — Types et variables

> Exercice associé : `exercices/01_bases/ex01_types_et_variables.py`

## Déclaration de variables

Python n'a pas de mot-clé `var`, `let`, ou `const`. On assigne directement.

```python
# Python
nom = "Alice"
age = 30
actif = True
```

```typescript
// TypeScript équivalent
const nom = "Alice"
let age = 30
const actif = true
```

Les variables Python sont **toujours mutables** (pas d'équivalent `const`). La convention pour signaler une constante est le nom en MAJUSCULES :

```python
MAX_CONNEXIONS = 100  # convention "ne pas modifier"
```

## Type hints (annotations de type)

Optionnels à l'exécution, mais recommandés pour la lisibilité et mypy :

```python
nom: str = "Alice"
age: int = 30
prix: float = 9.99
actif: bool = True
```

Python ne les vérifie **pas** au runtime — c'est juste de la documentation + analyse statique (mypy). Contrairement à TypeScript où les types disparaissent à la compilation, mypy est un outil séparé.

## Types de base

| Python | Java | TypeScript | Notes |
|--------|------|------------|-------|
| `int` | `int` / `long` | `number` | taille illimitée en Python |
| `float` | `double` | `number` | |
| `str` | `String` | `string` | immutable, guillemets simples ou doubles |
| `bool` | `boolean` | `boolean` | `True` / `False` (majuscule) |
| `None` | `null` | `null` / `undefined` | |

## Strings

```python
prenom = "Alice"
age = 30

# f-string (≈ template literals JS : `Bonjour ${prenom}`)
message = f"Bonjour {prenom}, tu as {age} ans"

# multi-ligne
texte = """
Première ligne
Deuxième ligne
"""

# méthodes courantes
"hello".upper()        # "HELLO"
"  hello  ".strip()    # "hello"   (≈ .trim())
"hello".replace("l", "r")  # "herro"
"a,b,c".split(",")     # ["a", "b", "c"]
```

## Listes (≈ ArrayList / Array)

```python
fruits: list[str] = ["pomme", "banane", "cerise"]

fruits[0]       # "pomme"
fruits[-1]      # "cerise"  (index négatif = depuis la fin)
fruits[1:3]     # ["banane", "cerise"]  (slicing)

fruits.append("kiwi")   # ajoute à la fin
fruits.pop()            # retire et retourne le dernier
len(fruits)             # taille
```

## Dictionnaires (≈ Map / HashMap)

```python
personne: dict[str, str | int] = {
    "nom": "Alice",
    "age": 30,
}

personne["nom"]                    # "Alice"
personne.get("email", "inconnu")   # valeur par défaut si clé absente
personne["email"] = "a@b.com"      # ajout
"nom" in personne                  # True  (≈ .containsKey())
personne.keys()                    # dict_keys(["nom", "age", "email"])
personne.items()                   # paires (clé, valeur)
```

## Union de types

```python
# Python 3.10+
valeur: int | str = 42
valeur = "quarante-deux"  # aussi valide

# Valeur optionnelle (peut être None)
email: str | None = None
```

```typescript
// TypeScript équivalent
let valeur: number | string = 42
let email: string | null = null
```
