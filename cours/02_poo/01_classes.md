# 01 — Classes et héritage

> Exercice associé : `exercices/02_poo/ex01_classes.py`

## Définir une classe

```python
class Animal:
    def __init__(self, nom: str, age: int) -> None:
        self.nom = nom   # attribut d'instance
        self.age = age

    def parler(self) -> str:
        raise NotImplementedError
```

```java
// Java équivalent
public class Animal {
    private String nom;
    private int age;

    public Animal(String nom, int age) {
        this.nom = nom;
        this.age = age;
    }

    public String parler() {
        throw new UnsupportedOperationException();
    }
}
```

Points clés :
- `__init__` = constructeur
- `self` = `this` — **toujours** premier paramètre des méthodes d'instance, mais jamais passé à l'appel
- Pas de `public`/`private` — convention : `_attribut` (usage interne), `__attribut` (name mangling)

## Instanciation

```python
chat = Animal("Felix", 3)   # pas de `new`
print(chat.nom)             # "Felix"
```

```java
Animal chat = new Animal("Felix", 3);
```

## Héritage

```python
class Chien(Animal):          # class Chien extends Animal
    def parler(self) -> str:
        return "Woof!"

    def __init__(self, nom: str, age: int, race: str) -> None:
        super().__init__(nom, age)   # super()
        self.race = race
```

```java
public class Chien extends Animal {
    private String race;

    public Chien(String nom, int age, String race) {
        super(nom, age);
        this.race = race;
    }

    @Override
    public String parler() { return "Woof!"; }
}
```

## Méthodes spéciales (dunder methods)

Les méthodes entourées de `__` définissent des comportements built-in :

```python
class Point:
    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __repr__(self) -> str:       # ≈ toString()
        return f"Point({self.x}, {self.y})"

    def __eq__(self, other: object) -> bool:   # ≈ equals()
        if not isinstance(other, Point):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def __add__(self, other: "Point") -> "Point":  # surcharge de +
        return Point(self.x + other.x, self.y + other.y)
```

```python
p1 = Point(1, 2)
p2 = Point(3, 4)
print(p1)        # Point(1, 2)   ← __repr__
p1 == p2         # False          ← __eq__
p1 + p2          # Point(4, 6)   ← __add__
```

## @property (getter/setter)

```python
class Cercle:
    def __init__(self, rayon: float) -> None:
        self._rayon = rayon

    @property
    def rayon(self) -> float:        # getter
        return self._rayon

    @rayon.setter
    def rayon(self, valeur: float) -> None:   # setter
        if valeur < 0:
            raise ValueError("Le rayon doit être positif")
        self._rayon = valeur

    @property
    def aire(self) -> float:         # propriété calculée (read-only)
        import math
        return math.pi * self._rayon ** 2
```

```python
c = Cercle(5)
c.rayon        # 5.0   (appel de getter, sans parenthèses)
c.rayon = 10   # appel de setter
c.aire         # 314.15...
```

```typescript
// TypeScript équivalent
class Cercle {
    private _rayon: number
    get rayon() { return this._rayon }
    set rayon(v: number) { ... }
    get aire() { return Math.PI * this._rayon ** 2 }
}
```

## @dataclass (≈ record Java / interface TypeScript)

Pour les classes qui sont juste des conteneurs de données :

```python
from dataclasses import dataclass

@dataclass
class Point:
    x: float
    y: float

# Python génère automatiquement __init__, __repr__, __eq__
p = Point(3.0, 4.0)
print(p)        # Point(x=3.0, y=4.0)
p == Point(3.0, 4.0)  # True
```

Équivalent à écrire manuellement :
```python
class Point:
    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y
    def __repr__(self): ...
    def __eq__(self, other): ...
```

Pour un dataclass immutable (≈ `record` Java 16+) :
```python
@dataclass(frozen=True)
class Point:
    x: float
    y: float
```

## Classe abstraite (≈ abstract class Java)

```python
from abc import ABC, abstractmethod

class Forme(ABC):
    @abstractmethod
    def aire(self) -> float:
        ...

class Carre(Forme):
    def __init__(self, cote: float) -> None:
        self.cote = cote

    def aire(self) -> float:
        return self.cote ** 2

# Forme()   → TypeError: impossible d'instancier une classe abstraite
```
