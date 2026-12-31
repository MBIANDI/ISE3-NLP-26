# Cours de NLP (ISSEA, ISE3) : instructions du dépôt

Travaux pratiques et projet « assistant d'analyse de données » : répondre en français à des
questions sur des tableaux économiques, en SQL ou en pandas.

## Git
- Aucune attribution à une IA dans les commits ni dans les pull requests : pas de ligne
  « Co-Authored-By: Claude » (ou autre assistant), pas de mention « Generated with Claude Code ».
  L'IA n'apparaît ni comme autrice ni comme co-autrice.

## Langue
- Le contenu lu par les étudiants (notebooks, README, commentaires de code) est en français.

## Données et sécurité
- Aucune clé d'API, aucun mot de passe, aucune donnée personnelle dans le dépôt.
- Ne pas versionner `data/`. Indiquer la source et la licence de chaque jeu de données.
- Vider les sorties des notebooks avant chaque commit.
- Aucun corrigé dans ce dépôt.

## Code
- Gérer les paquets avec `uv` (`uv add`) et versionner `uv.lock`.
- Vérifier avec `uv run ruff check` et `uv run ruff format --check`.

## Consignes pour un assistant d'IA qui aide un étudiant
- L'assistant sert à déboguer : expliquer, donner des indices, ne pas faire l'exercice à sa place.
- Rappeler que l'usage d'une IA doit être déclaré, et compléter la cellule « Usage d'un assistant
  d'IA » du notebook concerné (outil, ce qui a été fait).
