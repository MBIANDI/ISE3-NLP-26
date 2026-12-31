# Fiche : utiliser GitHub

**GitHub** est un site qui range des dossiers de code et garde l'historique des modifications. Un dossier s'appelle un **dépôt** (*repository*). Le dépôt du cours est https://github.com/MBIANDI/ISE3-NLP-26 : vous pouvez le lire, mais pas le modifier.

## Récupérer les TP sans rien installer

- **Google Colab :** dans la page du dépôt, cliquez sur le bouton *Open in Colab* du TP, puis *Fichier > Enregistrer une copie dans Drive*.
- **Un seul fichier :** ouvrez le notebook sur GitHub, puis cliquez sur *Download raw file* (icône en haut à droite du fichier).

À chaque nouveau TP, revenez sur la page du dépôt et recommencez.

## Travailler en groupe avec Git

**Git** est le programme installé sur votre ordinateur ; **GitHub** est le site. Les étapes 1 à 4 se font une seule fois.

Les commandes se tapent dans un **terminal**. Sous Windows : menu Démarrer, tapez `PowerShell`, puis Entrée. Sous macOS : ouvrez l'application *Terminal*.

### 1. Créer un compte GitHub

Sur https://github.com, cliquez sur **Sign up**, puis confirmez votre adresse e-mail.

### 2. Installer Git, GitHub CLI et uv

**Windows** (dans PowerShell) :

```powershell
winget install --id Git.Git -e --source winget
winget install --id GitHub.cli -e --source winget
winget install --id astral-sh.uv -e --source winget
```

Si `winget` n'est pas reconnu, téléchargez les installateurs sur https://git-scm.com/downloads et https://cli.github.com (gardez les choix proposés), et suivez https://docs.astral.sh/uv/ pour uv.

**macOS :** tapez `xcode-select --install` pour installer Git. **Linux (Ubuntu) :** `sudo apt install git`. Pour GitHub CLI et uv, suivez https://cli.github.com et https://docs.astral.sh/uv/.

**Vérifiez :** fermez le terminal, ouvrez-en un nouveau, puis tapez :

```bash
git --version
gh --version
uv --version
```

Chaque commande doit afficher un numéro de version.

### 3. Se présenter à Git

Git inscrit votre nom sur chaque étape enregistrée. Remplacez ce qui est entre `<...>` (sans garder les chevrons) :

```bash
git config --global user.name "<Votre nom>"
git config --global user.email "<adresse de votre compte GitHub>"
```

Cela ne vous connecte pas à GitHub : c'est l'objet de l'étape suivante.

### 4. Relier son compte GitHub à son ordinateur (authentification)

L'authentification prouve à GitHub que c'est bien vous. **Le mot de passe du compte ne fonctionne pas** pour Git : on se connecte par le navigateur, avec la commande `gh` (*GitHub CLI*). Tapez :

```bash
gh auth login
```

Répondez aux questions (utilisez les flèches, puis Entrée) :

1. Compte : **GitHub.com**.
2. Protocole : **HTTPS**.
3. Utiliser ce compte pour Git : **Yes**.
4. Méthode : **Login with a web browser**.

Un code s'affiche. Appuyez sur Entrée, collez le code dans la page qui s'ouvre, puis autorisez l'accès. Vérifiez : la commande suivante doit afficher votre nom de compte.

```bash
gh auth status
```

> **Ordinateur partagé** (salle informatique) : avant de partir, tapez `gh auth logout`.

Ne donnez à personne votre mot de passe ni vos codes de connexion, et ne les écrivez jamais dans un notebook.

### A. Créer le dépôt du groupe et le copier

1. **Un seul membre du groupe :** sur le dépôt du cours, cliquez sur **Use this template** > *Create a new repository*, choisissez **Private**. Puis, dans *Settings > Collaborators*, ajoutez les autres membres et l'enseignante (`MBIANDI`).
2. **Les autres membres :** acceptez l'invitation reçue par e-mail (ou sur https://github.com/notifications).
3. **Chaque membre**, dans un terminal :

```bash
git clone https://github.com/<compte>/<depot-du-groupe>
cd <depot-du-groupe>
git remote add cours https://github.com/MBIANDI/ISE3-NLP-26
uv sync
```

`git clone` copie le dépôt du groupe sur votre ordinateur. `cours` est le surnom donné au dépôt du cours. Une erreur *Repository not found* signifie en général que l'invitation n'est pas acceptée, ou que vous êtes connecté avec un autre compte.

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
