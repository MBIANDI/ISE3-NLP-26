# Fiche : utiliser GitHub

**GitHub** est un site qui range des dossiers de code et garde l'historique des modifications. Un dossier s'appelle un **dépôt** (*repository*). Le dépôt du cours est https://github.com/MBIANDI/ISE3-NLP-26 : vous pouvez le lire, mais pas le modifier.

## Récupérer les TP sans rien installer

- **Google Colab :** dans la page du dépôt, cliquez sur le bouton *Open in Colab* du TP, puis *Fichier > Enregistrer une copie dans Drive*.
- **Un seul fichier :** ouvrez le notebook sur GitHub, puis cliquez sur *Download raw file* (icône en haut à droite du fichier).

À chaque nouveau TP, revenez sur la page du dépôt et recommencez.

## Travailler en groupe avec Git

### A. Une seule fois, au début

1. Créez un compte sur github.com.
2. Installez [Git](https://git-scm.com) et [uv](https://docs.astral.sh/uv/).
3. Un seul membre du groupe : sur le dépôt du cours, cliquez sur **Use this template** > *Create a new repository*, choisissez **Private**. Puis, dans *Settings > Collaborators*, ajoutez les autres membres et l'enseignante (`MBIANDI`).
4. Chaque membre ouvre un terminal et tape, en remplaçant ce qui est entre `<...>` :

```bash
git config --global user.name "<Votre nom>"
git config --global user.email "<votre adresse e-mail>"
git clone https://github.com/<compte>/<depot-du-groupe>
cd <depot-du-groupe>
git remote add cours https://github.com/MBIANDI/ISE3-NLP-26
uv sync
```

`git clone` copie le dépôt du groupe sur votre ordinateur (GitHub peut vous demander de vous connecter). `cours` est le surnom donné au dépôt du cours.

### B. Récupérer un nouveau TP

Quand un TP est annoncé, depuis le dossier de votre dépôt :

```bash
git pull
git fetch cours
git checkout cours/main -- notebooks/01bis_word2vec_rnn.ipynb donnees pyproject.toml uv.lock
uv sync
```

Cet exemple récupère le TP 1 bis. Pour un autre TP, remplacez le nom du notebook par celui qui est annoncé (la liste est dans le `README.md` du dépôt du cours).

> **Attention :** ne nommez que le **nouveau** notebook. Récupérer tout le dossier `notebooks` écraserait vos réponses aux TP précédents.

### C. Enregistrer et envoyer votre travail

Videz d'abord les sorties (*Edit > Clear Outputs of All Cells*) et enregistrez le notebook. Puis :

```bash
git add -A
git commit -m "TP 1 terminé"
git pull --no-rebase --no-edit
git push
```

`commit` enregistre une étape sur votre ordinateur ; `push` l'envoie sur GitHub. Tant que vous n'avez pas fait `push`, les autres ne voient rien.

**En cas de problème :** tapez `git status`, qui dit où vous en êtes. Évitez de modifier à deux le même notebook en même temps : les conflits sur les notebooks sont difficiles à corriger.
