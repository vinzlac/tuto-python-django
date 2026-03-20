# Tuto Python & Django

Projet d'apprentissage Python + Django pour un développeur Java/TypeScript.

## Stack

| Outil | Rôle | Équivalent JS/Java |
|-------|------|--------------------|
| [uv](https://docs.astral.sh/uv/) | gestionnaire de paquets + venv | `npm` / Maven |
| `pyproject.toml` | config projet | `package.json` / `pom.xml` |
| [Ruff](https://docs.astral.sh/ruff/) | linter + formatter | ESLint + Prettier |
| [mypy](https://mypy.readthedocs.io/) | vérification de types | TypeScript compiler |
| [pytest](https://docs.pytest.org/) | tests | Jest / JUnit |
| Django 6 + DRF | framework web | Spring Boot + Express |

## Prérequis

- [uv](https://docs.astral.sh/uv/getting-started/installation/) installé (`brew install uv` sur macOS)

## Installation

```bash
# Installer les dépendances (crée automatiquement le .venv)
uv sync

# Vérifier que tout fonctionne
uv run python -c "import django; print(django.__version__)"
```

## Structure

```
tuto-python-django/
├── cours/
│   ├── 01_bases/           # 01_types_et_variables.md, 02_modules_et_main.md
│   ├── 02_poo/             # 01_classes.md
│   ├── 03_collections/     # 01_list_dict.md
│   ├── 04_async/
│   └── 05_tests/
├── exercices/
│   ├── 01_bases/           # ex01_types_et_variables.py
│   ├── 02_poo/             # ex01_classes.py
│   ├── 03_collections/     # ex01_list_dict.py
│   ├── 04_async/
│   └── 05_tests/
└── django_project/         # Projet Django (startproject)
```

Workflow recommandé : lire le cours → faire l'exercice → lancer les tests.

## Workflow des exercices

Chaque exercice suit le cycle **RED → GREEN** (TDD) :

1. Lancer les tests → ils échouent (RED)
2. Compléter le code jusqu'à ce qu'ils passent (GREEN)

```bash
# Lancer tous les tests
uv run pytest exercices/ --no-cov -v

# Lancer un fichier spécifique
uv run pytest exercices/01_bases/ex01_types_et_variables.py -v

# Avec couverture de code
uv run pytest exercices/
```

### Fichiers générés par la couverture

Quand pytest mesure la couverture (config par défaut du projet), **Coverage.py** crée notamment :

| Fichier / dossier | Rôle |
|-------------------|------|
| **`.coverage`** | Données brutes (binaire / base interne) : quelles lignes ont été exécutées. Ce n’est pas un rapport lisible. |
| **`htmlcov/`** | Rapport HTML (si tu lances pytest avec `--cov-report=html`). |

Ces artefacts sont listés dans **`.gitignore`** pour ne pas les versionner.

**Si `.coverage` apparaît encore dans Git** alors qu’il est dans `.gitignore` : le fichier a probablement été **commité avant** l’entrée au `.gitignore`. Git continue de suivre les fichiers déjà trackés ; il faut le retirer de l’index (le fichier reste sur le disque) :

```bash
git rm --cached .coverage
```

Puis committer ce changement avec le reste.

## Commandes Django

```bash
# Démarrer le serveur de dev
uv run python manage.py runserver

# Créer les migrations
uv run python manage.py makemigrations

# Appliquer les migrations
uv run python manage.py migrate

# Créer une nouvelle app Django
uv run python manage.py startapp mon_app

# Shell Django interactif
uv run python manage.py shell
```

## Qualité de code

```bash
# Linter + formatter (Ruff)
uv run ruff check .
uv run ruff format .

# Vérification des types (mypy)
uv run mypy .
```

## Extensions VS Code

Ouvrir le projet dans VS Code affichera une notification pour installer les extensions recommandées (`.vscode/extensions.json`).

Extensions clés :
- **ms-python.python** + **Pylance** — autocomplétion, IntelliSense
- **charliermarsh.ruff** — lint + format au save (comme ESLint)
- **batisteo.vscode-django** — support templates Django
- **ms-python.mypy-type-checker** — erreurs de types inline

## Aide-mémoire Java/TS → Python

| Java / TypeScript | Python |
|-------------------|--------|
| `String s = "hi"` | `s: str = "hi"` |
| `var s = "hi"` | `s = "hi"` |
| `s.length()` | `len(s)` |
| `liste.get(i)` | `liste[i]` |
| `Map<K,V>` | `dict[K, V]` |
| `liste.stream().map(f)` | `[f(x) for x in liste]` |
| `liste.stream().filter(p)` | `[x for x in liste if p(x)]` |
| `class A extends B` | `class A(B)` |
| `super()` | `super().__init__()` |
| `this` | `self` |
| `null` | `None` |
| `instanceof` | `isinstance(x, Type)` |
| `try/catch` | `try/except` |
| `throws Exception` | pas d'équivalent (exceptions non checkées) |
| `interface` | `Protocol` (mypy) ou `ABC` |
| `record` / `data class` | `@dataclass` |
| `` `Hello ${name}` `` | `f"Hello {name}"` |
