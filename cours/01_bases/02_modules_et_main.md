# 02 — Modules et `__name__`

## Qu'est-ce qu'un module ?

En Python, **chaque fichier `.py` est un module**. Son nom de module = son nom de fichier sans `.py`.

```
utils.py        →  module "utils"
mon_app/vues.py →  module "mon_app.vues"
```

C'est l'équivalent d'un fichier TypeScript/ES module, ou d'une classe Java dans son propre fichier.

## Importer un module

```python
# importer tout le module
import math
math.sqrt(16)  # 4.0

# importer des noms spécifiques (≈ named imports ES6)
from math import sqrt, pi
sqrt(16)  # 4.0

# alias
import numpy as np          # convention courante
from datetime import date as Date
```

```typescript
// TypeScript équivalent
import * as math from "./math"
import { sqrt, pi } from "./math"
import * as np from "numpy"
```

## La variable `__name__`

Quand Python charge un fichier, il lui attribue automatiquement une variable `__name__`.

Sa valeur dépend de **comment** le fichier est utilisé :

| Utilisation | Valeur de `__name__` |
|-------------|----------------------|
| `python mon_fichier.py` | `"__main__"` |
| `import mon_fichier` | `"mon_fichier"` |
| `from mon_fichier import ...` | `"mon_fichier"` |

## Le pattern `if __name__ == "__main__"`

```python
# utils.py

def addition(a: int, b: int) -> int:
    return a + b

def soustraction(a: int, b: int) -> int:
    return a - b

if __name__ == "__main__":
    # Ce bloc ne s'exécute QUE si on lance : python utils.py
    # Il est ignoré si quelqu'un fait : import utils
    print(addition(2, 3))
```

**Cas 1 — exécution directe :**
```
$ python utils.py
5          ← le print s'exécute
```

**Cas 2 — import depuis un autre fichier :**
```python
# main.py
import utils           # le print NE s'exécute PAS
print(utils.addition(10, 5))  # → 15
```

## Analogie Java

```java
// Java
public class Utils {
    public static int addition(int a, int b) { return a + b; }

    public static void main(String[] args) {  // ← point d'entrée
        System.out.println(addition(2, 3));
    }
}
```

```python
# Python équivalent
def addition(a: int, b: int) -> int:
    return a + b

if __name__ == "__main__":   # ← point d'entrée
    print(addition(2, 3))
```

En Java, le compilateur sait que `main()` est le point d'entrée par sa signature. En Python, c'est cette vérification explicite qui joue ce rôle.

## Pourquoi c'est utile ?

Un même fichier peut servir de **bibliothèque** (importé) ET de **script** (exécuté directement) :

```python
# convertisseur.py

def celsius_en_fahrenheit(c: float) -> float:
    return c * 9 / 5 + 32

if __name__ == "__main__":
    # script rapide pour tester en ligne de commande
    import sys
    temp = float(sys.argv[1])
    print(f"{temp}°C = {celsius_en_fahrenheit(temp)}°F")
```

```
$ python convertisseur.py 100
100.0°C = 212.0°F
```

Mais depuis un autre module :
```python
from convertisseur import celsius_en_fahrenheit
# le bloc __main__ n'est pas déclenché
```

## Dans ce projet

Les exercices n'ont pas de bloc `__main__` — ils sont conçus pour être lancés avec **pytest**, pas avec `python fichier.py`. pytest découvre et exécute automatiquement toutes les fonctions `test_*`, sans point d'entrée explicite.
