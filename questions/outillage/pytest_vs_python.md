# Questions — pytest vs `python`

---

## À la place de `uv run pytest <fichier>`, peut-on aussi lancer `python ...` ?

Oui, deux façons :

**Option 1 — activer le venv d'abord** :
```bash
source .venv/bin/activate
pytest exercices/01_bases/ex01_types_et_variables.py -v
python manage.py runserver
deactivate  # pour quitter
```

**Option 2 — `uv run python` directement** :
```bash
uv run python -m pytest exercices/01_bases/ex01_types_et_variables.py -v
```

`uv run` est l'équivalent de `npx` — il exécute dans le venv sans l'activer. C'est la façon recommandée avec uv car elle fonctionne quel que soit le répertoire courant.

---

## Quelle est la différence entre `python <fichier>` et `pytest <fichier>` ?

| | `python fichier.py` | `pytest fichier.py` |
|--|---------------------|---------------------|
| Point d'entrée | `if __name__ == "__main__":` | toutes les fonctions `test_*` |
| Obligation | aucune fonction imposée | convention de nommage `test_` |
| Usage | script, application | tests automatisés |

Analogie :

| | Python | Java | TypeScript |
|--|--------|------|------------|
| Exécution directe | `if __name__ == "__main__"` | `public static void main(...)` | pas de convention native |
| Tests | `def test_*()` + pytest | `@Test` + JUnit | `it(...)` + Jest |

Dans ce projet, les exercices n'ont pas de bloc `__main__` — ils sont conçus uniquement pour pytest.
