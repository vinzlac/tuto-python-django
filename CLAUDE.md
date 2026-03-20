# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

Always prefix Python/Django commands with `uv run`.

```bash
# Tests
uv run pytest exercices/ --no-cov -v          # tous les exercices, sans couverture
uv run pytest exercices/02_poo/ex01_classes.py -v  # un seul fichier
uv run pytest exercices/                       # avec couverture (défaut : --cov-fail-under=80)

# Django
uv run python manage.py runserver
uv run python manage.py startapp <nom>
uv run python manage.py makemigrations && uv run python manage.py migrate
uv run python manage.py shell

# Qualité
uv run ruff check .
uv run ruff format .
uv run mypy .

# Dépendances
uv add <package>
uv add --dev <package>
uv sync
```

## Architecture

Ce projet est un espace d'apprentissage Python + Django structuré en trois parties distinctes.

### Cours (`cours/`)

Chaque dossier correspond au module d'exercice de même numéro. Les fichiers suivent la convention `NN_nom.md`. Ils expliquent les concepts avec des parallèles Java/TypeScript avant de faire l'exercice associé.

### Exercices (`exercices/`)

Chaque module correspond à un thème. Les fichiers suivent la convention `exNN_nom.py` et embarquent leurs propres tests pytest (fonctions `test_*` en bas de fichier). Le workflow attendu est RED → GREEN : les tests échouent tant que le code n'est pas complété.

- `01_bases/` — types, variables, f-strings
- `02_poo/` — classes, héritage, `@dataclass`
- `03_collections/` — list/dict comprehensions, `zip`, `enumerate`
- `04_async/` — `async`/`await`, `asyncio`
- `05_tests/` — patterns pytest avancés

### Projet Django (`django_project/`)

Généré par `startproject`. `DJANGO_SETTINGS_MODULE` est fixé à `django_project.settings` dans `pyproject.toml` — pytest-django l'utilise automatiquement.

Les nouvelles apps Django créées avec `startapp` doivent être ajoutées dans `INSTALLED_APPS` dans `django_project/settings.py`.

## Outillage

- **Ruff** remplace black + flake8 + isort. Règles actives : `E, F, I, N, UP` (pycodestyle, pyflakes, isort, naming, pyupgrade).
- **mypy** en mode `strict` avec le plugin `mypy_django_plugin` — tous les fichiers doivent avoir des type hints complets.
- La couverture de code est configurée à 80% minimum (`--cov-fail-under=80`). Pour itérer vite sur un exercice, passer `--no-cov`.
- Les artefacts **`.coverage`**, **`.coverage.*`** et **`htmlcov/`** sont dans `.gitignore`. Si un fichier était déjà versionné, utiliser `git rm --cached <fichier>`.
- Git (couverture, `.gitignore`, **Conventional Commits**) : `docs/git.md`.
