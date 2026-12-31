# Données des TP

## `questions_sql.csv`

Questions en français et requêtes SQL sur un tableau **fictif** `regions`
(`region`, `annee`, `pib`, `population`, `inflation`, `chomage`). Aucune valeur n'est réelle.

- **Source** : gabarits écrits avec l'aide d'une IA pour ce cours, puis développés par
  `scripts/generer_donnees.py`. Chaque requête est exécutée avec SQLite avant d'être gardée.
- **Licence** : à préciser par l'enseignante.
- **Colonnes** : `question`, `sql`, `type` (`tri` ou `agregation`), `cible` (colonne de tri ou
  fonction d'agrégation), `jeu` (`entrainement` ou `test`).

Les formulations de `test` ne servent jamais à l'entraînement.
