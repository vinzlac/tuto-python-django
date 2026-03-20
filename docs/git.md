# Git dans ce projet

Bonnes pratiques et pièges fréquents liés à Git, aux artefacts de couverture et aux messages de commit.

## Fichiers générés par la couverture

Quand pytest mesure la couverture (config par défaut du projet avec **pytest-cov**), **Coverage.py** crée notamment :

| Fichier / dossier | Rôle |
|-------------------|------|
| **`.coverage`** | Données brutes (binaire / base interne) : quelles lignes ont été exécutées. Ce n’est pas un rapport lisible. |
| **`.coverage.*`** | Fragments en exécution parallèle (ex. workers pytest-xdist). |
| **`htmlcov/`** | Rapport HTML si tu lances pytest avec `--cov-report=html`. |

Ces artefacts sont listés dans **`.gitignore`** pour ne pas les versionner.

### Fichier encore suivi par Git malgré le `.gitignore`

**`.gitignore` ne s’applique qu’aux fichiers non suivis.** Si un fichier a été **commité avant** d’être ignoré, Git continue de le suivre.

Pour **retirer `.coverage` de l’index** tout en le gardant sur le disque :

```bash
git rm --cached .coverage
```

Puis committer ce changement. Après ça, les mises à jour locales de `.coverage` ne seront plus proposées par Git.

## Conventional Commits

Une convention courante pour les messages de commit est **[Conventional Commits](https://www.conventionalcommits.org/)** : un **type** en tête, puis une courte description.

### Forme typique

```
<type>(scope optionnel): description courte

corps et pied de page optionnels (breaking change, lien issue…)
```

Exemples : `feat(auth): connexion OAuth`, `fix(api): code 500 sur /users`, `docs: README installation`.

### Types souvent utilisés

| Type | Usage |
|------|--------|
| **feat** | Nouvelle fonctionnalité |
| **fix** | Correction de bug |
| **docs** | Documentation uniquement |
| **style** | Formatage, sans changer la logique |
| **refactor** | Restructuration, comportement inchangé |
| **test** | Tests |
| **perf** | Performances |
| **ci** / **build** | CI, build, outillage de compilation |
| **chore** | Maintenance « de fond » : config, `.gitignore`, dépendances mineures, tâches annexes — pas une feature utilisateur ni un bugfix métier |

### D’où vient le mot « chore » ?

En anglais, une *chore* est une **corvée** ou une **tâche répétitive / de maintenance**. Dans le jargon développement, ce type de commit étiquette ce travail « en coulisses » plutôt qu’une évolution produit.

Ce n’est **pas** une règle imposée par Git : c’est une **convention d’équipe** utile pour :

- lire l’historique rapidement ;
- générer des changelogs ;
- enchaîner avec du versioning automatique (semver) dans certains workflows.

La liste exacte des types peut varier selon le projet ; la spec officielle sert de base commune.
