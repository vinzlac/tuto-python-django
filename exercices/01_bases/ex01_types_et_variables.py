"""
Exercice 01 - Types et variables
=================================
Pour un dev Java/TypeScript :
- Pas de déclaration de type obligatoire (mais type hints recommandés)
- Pas de `const` / `let` / `var` → juste `x = 42`
- Les types de base : int, float, str, bool, list, dict, tuple, set
"""

# --- À compléter ---

# 1. Créez une variable `nom` de type str
nom: str = "John"  # remplacez "" par votre prénom

# 2. Créez une variable `age` de type int
age: int = 20  # remplacez 0 par votre âge

# 3. Créez un dict (≈ Map<String, Any> en Java) avec vos infos
profil: dict[str, str | int] = {"nom": "John", "age": 20}  # à remplir

# 4. Affichez une f-string (≈ template literals JS : `${var}`)
print(f"Bonjour {nom}, tu as {age} ans")


# --- Tests ---
def test_types_et_variables() -> None:
    assert isinstance(nom, str), "nom doit être une str"
    assert isinstance(age, int), "age doit être un int"
    assert "nom" in profil or len(profil) > 0, "profil ne doit pas être vide"
