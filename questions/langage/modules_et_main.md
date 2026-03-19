# Questions — Modules et `__name__`

---

## Je ne comprends pas cette histoire de `if __name__` et de module

En Python, chaque fichier `.py` est un **module**. Quand Python charge un fichier, il lui attribue automatiquement une variable `__name__` dont la valeur dépend de comment le fichier est utilisé :

| Utilisation | Valeur de `__name__` |
|-------------|----------------------|
| `python mon_fichier.py` | `"__main__"` |
| `import mon_fichier` | `"mon_fichier"` |

Le pattern `if __name__ == "__main__":` signifie : **"exécute ce bloc seulement si je suis le fichier de départ"**.

```python
def addition(a, b):
    return a + b

if __name__ == "__main__":
    print(addition(2, 3))  # affiché seulement avec : python utils.py
                           # ignoré avec : import utils
```

Analogie Java : c'est l'équivalent de `public static void main(String[] args)`.
En Java c'est le compilateur qui désigne le point d'entrée par la signature. En Python c'est cette vérification explicite.

> Cours complet : `cours/01_bases/02_modules_et_main.md`

---

## Si on fait `python <fichier>`, il cherche une fonction `main` ?

Non. Python n'impose aucune fonction `main`. Il exécute le fichier de haut en bas.

La convention est d'avoir un bloc `if __name__ == "__main__":` qui appelle une fonction `main()`, mais ce n'est pas obligatoire :

```python
if __name__ == "__main__":
    print("ça marche aussi sans fonction main()")
```

C'est différent de Java où `public static void main(String[] args)` est une exigence formelle du runtime.
