"""
Exercice 01 - Classes et héritage
===================================
Pour un dev Java/TypeScript :
- `__init__` = constructeur
- `self` = `this`
- Pas de `private`/`public` → convention : `_attribut` (protected), `__attribut` (name-mangled)
- `@property` ≈ getter Java / get accessor TypeScript
- Héritage : `class Chien(Animal)` au lieu de `class Chien extends Animal`
- `super().__init__()` = `super()`
"""
from dataclasses import dataclass


# --- À compléter ---

class Animal:
    def __init__(self, nom: str, age: int) -> None:
        self.nom = nom
        self.age = age

    def parler(self) -> str:
        raise NotImplementedError

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(nom={self.nom!r}, age={self.age})"


# 1. Créez une classe Chien qui hérite de Animal
#    → parler() retourne "Woof!"
# class Chien(Animal): ...

# 2. Utilisez @dataclass pour une version simplifiée (≈ record Java / interface TypeScript)
@dataclass
class Point:
    x: float
    y: float

    def distance_origine(self) -> float:
        return (self.x**2 + self.y**2) ** 0.5


# --- Tests ---
def test_heritage() -> None:
    # chien = Chien("Rex", 3)
    # assert chien.parler() == "Woof!"
    # assert chien.nom == "Rex"
    pass


def test_dataclass() -> None:
    p = Point(3.0, 4.0)
    assert p.distance_origine() == 5.0
