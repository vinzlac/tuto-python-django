# Questions — Packages et `__init__.py`

---

## Pourquoi y a-t-il un fichier `__init__.py` dans les dossiers d'exercices ?

`__init__.py` transforme un répertoire en **package Python**, c'est-à-dire un module qui contient d'autres modules.

Sans lui :
```
exercices/01_bases/ex01.py   →  fichier Python simple, non importable par chemin
```

Avec lui :
```python
from exercices.bases.ex01 import ma_fonction  # possible
```

Dans ce projet, ces fichiers sont **inutiles** — les exercices ne sont pas importés depuis d'autres fichiers, pytest les découvre directement sans avoir besoin de `__init__.py` (comportement par défaut depuis Python 3).

---

## Analogie TypeScript

C'est l'équivalent d'un `index.ts` dans un dossier qui ne servirait qu'à ré-exporter des modules :

```typescript
// index.ts — utile pour une lib
export { maFonction } from "./ex01"
```

Utile quand on construit une bibliothèque réutilisable. Pas nécessaire pour des scripts ou des tests isolés.

---

## Quand en a-t-on besoin ?

| Cas | `__init__.py` nécessaire ? |
|-----|---------------------------|
| Package importable par d'autres modules | oui |
| App Django (`startapp`) | oui (généré automatiquement) |
| Dossier de tests pytest | non (Python 3+) |
| Dossier d'exercices standalone | non |
