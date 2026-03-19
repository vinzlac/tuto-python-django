# Questions — `__pycache__` et bytecode

---

## Des fichiers `.pyc` ont été créés dans `__pycache__` après l'exécution des tests. C'est quoi ?

`__pycache__/` est généré automatiquement par Python à la première exécution d'un fichier.

**Ce qui se passe :**
1. Python compile le `.py` en **bytecode** (`.pyc`) — un format intermédiaire plus rapide à charger
2. Il le stocke dans `__pycache__/` pour éviter de recompiler si le source n'a pas changé

Le nom du fichier encode la version Python utilisée :
```
ex01_classes.cpython-312-pytest-9.0.2.pyc
          ↑              ↑
     nom du source   Python 3.12
```

**Analogie Java/TS :**

| | Python | Java | TypeScript |
|--|--------|------|------------|
| Fichier source | `.py` | `.java` | `.ts` |
| Bytecode / compilé | `.pyc` dans `__pycache__/` | `.class` | `.js` dans `dist/` |
| Géré par | Python automatiquement | `javac` | `tsc` |

La différence : en Python c'est entièrement transparent, tu n'as jamais à lancer la compilation manuellement.

Ces fichiers sont déjà ignorés par le `.gitignore` généré par `uv init` (`__pycache__/` et `*.py[oc]`).
