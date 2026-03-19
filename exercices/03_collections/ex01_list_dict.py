"""
Exercice 01 - Listes, Dicts et comprehensions
===============================================
Pour un dev Java/TypeScript :
- list comprehension : [x*2 for x in liste] ≈ liste.map(x => x*2)
- dict comprehension : {k: v for k, v in items}
- filter : [x for x in liste if x > 0] ≈ liste.filter(x => x > 0)
- enumerate : for i, val in enumerate(liste) ≈ liste.forEach((val, i) => ...)
- zip : for a, b in zip(l1, l2) ≈ l1.map((a, i) => [a, l2[i]])
"""

nombres = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# --- À compléter ---

# 1. List comprehension : doubles de nombres
doubles: list[int] = []  # [x*2 for x in nombres]

# 2. Filtrer les pairs uniquement
pairs: list[int] = []  # [x for x in nombres if x % 2 == 0]

# 3. Dict à partir de deux listes
cles = ["a", "b", "c"]
valeurs = [1, 2, 3]
mapping: dict[str, int] = {}  # {k: v for k, v in zip(cles, valeurs)}


# --- Tests ---
def test_list_comprehension() -> None:
    attendus = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
    assert doubles == attendus, f"Attendu {attendus}, obtenu {doubles}"


def test_filter() -> None:
    assert pairs == [2, 4, 6, 8, 10]


def test_dict_comprehension() -> None:
    assert mapping == {"a": 1, "b": 2, "c": 3}
