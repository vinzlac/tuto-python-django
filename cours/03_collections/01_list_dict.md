# 01 — Collections et comprehensions

> Exercice associé : `exercices/03_collections/ex01_list_dict.py`

## List comprehension

Syntaxe condensée pour transformer ou filtrer une liste. Équivalent fonctionnel de `.map()` et `.filter()` en JS.

```python
nombres = [1, 2, 3, 4, 5]

# map : transformer chaque élément
doubles = [x * 2 for x in nombres]
# → [2, 4, 6, 8, 10]

# filter : garder seulement certains éléments
pairs = [x for x in nombres if x % 2 == 0]
# → [2, 4]

# map + filter combinés
doubles_pairs = [x * 2 for x in nombres if x % 2 == 0]
# → [4, 8]
```

```typescript
// TypeScript équivalent
const doubles = nombres.map(x => x * 2)
const pairs = nombres.filter(x => x % 2 === 0)
const doublesPairs = nombres.filter(x => x % 2 === 0).map(x => x * 2)
```

## Dict comprehension

```python
cles = ["a", "b", "c"]
valeurs = [1, 2, 3]

# construire un dict depuis deux listes
mapping = {k: v for k, v in zip(cles, valeurs)}
# → {"a": 1, "b": 2, "c": 3}

# transformer un dict existant
prix = {"pomme": 1.0, "banane": 0.5}
prix_doubles = {fruit: p * 2 for fruit, p in prix.items()}
# → {"pomme": 2.0, "banane": 1.0}
```

## Set comprehension

```python
nombres = [1, 2, 2, 3, 3, 3]
uniques = {x for x in nombres}
# → {1, 2, 3}
```

## `zip` — itérer sur plusieurs listes en parallèle

```python
prenoms = ["Alice", "Bob", "Charlie"]
ages = [30, 25, 35]

for prenom, age in zip(prenoms, ages):
    print(f"{prenom} a {age} ans")
```

```typescript
// TypeScript — pas de zip natif, on utilise l'index
prenoms.forEach((prenom, i) => console.log(`${prenom} a ${ages[i]} ans`))
```

## `enumerate` — index + valeur

```python
fruits = ["pomme", "banane", "cerise"]

for i, fruit in enumerate(fruits):
    print(f"{i}: {fruit}")
# 0: pomme
# 1: banane
# 2: cerise
```

```typescript
fruits.forEach((fruit, i) => console.log(`${i}: ${fruit}`))
```

## `sorted` et `sort`

```python
nombres = [3, 1, 4, 1, 5]

# nouvelle liste triée (immutable)
tries = sorted(nombres)

# tri en place (mutable)
nombres.sort()

# tri par critère (≈ .sort((a, b) => ...) en JS)
mots = ["banane", "kiwi", "pomme"]
par_longueur = sorted(mots, key=len)
# → ["kiwi", "pomme", "banane"]

# ordre inverse
decroissant = sorted(nombres, reverse=True)
```

## Déstructuration (unpacking)

```python
# tuple unpacking (≈ destructuring JS)
x, y = 10, 20
premier, *reste = [1, 2, 3, 4, 5]
# premier = 1, reste = [2, 3, 4, 5]

# swap sans variable temporaire
a, b = b, a   # impossible aussi simplement en Java
```

```typescript
// TypeScript équivalent
const [x, y] = [10, 20]
const [premier, ...reste] = [1, 2, 3, 4, 5]
```

## Récapitulatif : quand utiliser quoi ?

| Besoin | Python | JS/TS |
|--------|--------|-------|
| Transformer | `[f(x) for x in l]` | `l.map(f)` |
| Filtrer | `[x for x in l if p(x)]` | `l.filter(p)` |
| Réduire | `sum(x for x in l)` | `l.reduce(...)` |
| Itérer avec index | `enumerate(l)` | `l.forEach((v, i) => ...)` |
| Itérer deux listes | `zip(l1, l2)` | `l1.map((v, i) => [v, l2[i]])` |
| Dict depuis listes | `{k: v for k, v in zip(...)}` | `Object.fromEntries(...)` |
