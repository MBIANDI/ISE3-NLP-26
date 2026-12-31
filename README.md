# NLP, ISSEA, ISE3 (2026)

Travaux pratiques du cours de traitement automatique des langues de l'ISSEA, cycle Ingénieur
Statisticien Économiste. Enseignante : Marie Thérèse MBIA NDI.

Le fil rouge du cours est un assistant qui répond en français à des questions sur des tableaux
économiques, en SQL ou en pandas.

**Débutant avec GitHub ?** Lisez d'abord la [fiche d'utilisation de GitHub](guide_github.md) :
elle explique pas à pas comment récupérer les TP au fur et à mesure et rendre votre travail.

## Les TP

| TP | Sujet | Où | Durée | Google Colab |
|---|---|---|---|---|
| 1 | [Du texte aux tokens](notebooks/01_tokenisation.ipynb) | À la maison | 30 min | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MBIANDI/ISE3-NLP-26/blob/main/notebooks/01_tokenisation.ipynb) |
| 1 bis | [word2vec et RNN](notebooks/01bis_word2vec_rnn.ipynb) | En séance | 1 h 45 | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MBIANDI/ISE3-NLP-26/blob/main/notebooks/01bis_word2vec_rnn.ipynb) |

## Trois façons de récupérer un TP

**1. Google Colab (le plus simple, rien à installer).** Cliquez sur le bouton « Open in Colab »
ci-dessus, puis *Fichier > Enregistrer une copie dans Drive*. Sans cette copie, votre travail
est perdu.

**2. Téléchargement.** Bouton vert **Code > Download ZIP**, puis décompressez l'archive.

**3. Dépôt de groupe (recommandé pour le projet).** Cliquez sur **Use this template** (et non
*Fork*), créez un dépôt **privé**, ajoutez l'enseignante (compte `MBIANDI`) dans
*Settings > Collaborators*, puis clonez votre dépôt.

## Travailler sur son ordinateur

Avec [uv](https://docs.astral.sh/uv/), depuis le dossier du dépôt :

```bash
uv sync
uv run jupyter lab
```

Une connexion est nécessaire à la première exécution du TP 1 (téléchargement du tokeniseur).

## Organisation

```
notebooks/   un notebook par TP
donnees/     jeux de données (source et licence dans donnees/README.md)
scripts/     génération des données et vérifications
projet/      fiche et documents du projet
```

## Remise

Notebook complété et exécuté de haut en bas, avec vos réponses et la déclaration d'usage d'un
assistant d'IA. Pour la séance 1, joignez la fiche `projet/fiche_projet.md` (une page).

Dans un dépôt de groupe, **videz les sorties** avant de valider (*Edit > Clear Outputs of All
Cells*) : la vérification automatique refuse les sorties.

## Usage d'un assistant d'IA

Il est autorisé pour **déboguer**, à condition de le **déclarer**. Vous devez pouvoir expliquer
chaque ligne que vous remettez.
