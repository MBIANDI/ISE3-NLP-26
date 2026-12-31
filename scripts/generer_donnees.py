"""Génère `donnees/questions_sql.csv` : des questions en français et leur requête SQL.

Les données sont fictives. Chaque requête est exécutée sur un tableau inventé avant d'être gardée.
"""

import csv
import random
import sqlite3
from itertools import permutations
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
ANNEES = [2020, 2021, 2022, 2023, 2024]
# colonne : (nom avec article, complément « de ... »)
COLONNES = {
    "pib": ("le PIB", "du PIB"),
    "population": ("la population", "de la population"),
    "inflation": ("l'inflation", "de l'inflation"),
    "chomage": ("le chômage", "du chômage"),
}
AGREGATS = {
    "AVG": [("Quelle est", "la moyenne"), ("Quelle est", "la valeur moyenne")],
    "SUM": [("Quel est", "le total"), ("Quelle est", "la somme")],
    "MAX": [("Quel est", "le maximum"), ("Quelle est", "la valeur maximale")],
    "MIN": [("Quel est", "le minimum"), ("Quelle est", "la valeur minimale")],
}


def creer_base() -> sqlite3.Connection:
    """Crée en mémoire le tableau fictif `regions`."""
    alea = random.Random(0)
    base = sqlite3.connect(":memory:")
    base.execute(
        "CREATE TABLE regions (region TEXT, annee INTEGER, pib REAL, population REAL, "
        "inflation REAL, chomage REAL)"
    )
    for region in ["Nord", "Sud", "Est", "Ouest", "Centre", "Littoral"]:
        for annee in ANNEES:
            valeurs = [round(alea.uniform(1, 100), 1) for _ in COLONNES]
            base.execute("INSERT INTO regions VALUES (?, ?, ?, ?, ?, ?)", [region, annee, *valeurs])
    return base


def questions_de_tri() -> list[dict]:
    """Questions où l'ordre des mots décide de la colonne de tri et de la colonne affichée."""
    gabarits = []
    for an in ANNEES:
        for montrer in ["affiche", "montre", "donne"]:
            for verbe in ["Trie", "Classe", "Range", "Ordonne"]:
                gabarits.append(
                    (f"{verbe} les régions selon {{x}} et {montrer} {{y}} en {an}.", an)
                )
                gabarits.append(
                    (f"En {an}, {verbe.lower()} les régions selon {{x}} et {montrer} {{y}}.", an)
                )
            gabarits.append(
                (f"{montrer.capitalize()} {{y}} des régions classées selon {{x}} en {an}.", an)
            )

    lignes = []
    for groupe, (gabarit, an) in enumerate(gabarits):
        for x, y in permutations(COLONNES, 2):
            question = gabarit.format(x=COLONNES[x][0], y=COLONNES[y][0])
            sql = f"SELECT region, {y} FROM regions WHERE annee = {an} ORDER BY {x} DESC;"
            lignes.append(
                {"question": question, "sql": sql, "type": "tri", "cible": x, "groupe": groupe}
            )
    return lignes


def questions_d_agregation() -> list[dict]:
    """Questions sur une moyenne, un total, un maximum ou un minimum."""
    lignes = []
    for fonction, formules in AGREGATS.items():
        for interrogatif, nom in formules:
            for colonne, (_, complement) in COLONNES.items():
                for an in ANNEES:
                    for debut in [interrogatif, "Calcule", "Donne"]:
                        fin = "?" if debut == interrogatif else "."
                        lignes.append(
                            {
                                "question": f"{debut} {nom} {complement} en {an} {fin}",
                                "sql": f"SELECT {fonction}({colonne}) FROM regions "
                                f"WHERE annee = {an};",
                                "type": "agregation",
                                "cible": fonction,
                                "groupe": -1,
                            }
                        )
    return lignes


def main() -> None:
    tri = questions_de_tri()
    agregation = questions_d_agregation()

    # Les formulations de test ne sont jamais vues à l'entraînement.
    groupes = sorted({ligne["groupe"] for ligne in tri})
    test = set(random.Random(42).sample(groupes, len(groupes) // 5))
    for ligne in tri:
        ligne["jeu"] = "test" if ligne["groupe"] in test else "entrainement"
    for ligne in agregation:
        ligne["jeu"] = "entrainement"

    base = creer_base()
    lignes = tri + agregation
    for ligne in lignes:
        assert base.execute(ligne["sql"]).fetchall(), ligne["sql"]
    assert len({ligne["question"] for ligne in lignes}) == len(lignes), "question en double"

    chemin = RACINE / "donnees" / "questions_sql.csv"
    with chemin.open("w", encoding="utf-8", newline="") as f:
        champs = ["question", "sql", "type", "cible", "jeu"]
        ecrivain = csv.DictWriter(f, champs, extrasaction="ignore", lineterminator="\n")
        ecrivain.writeheader()
        ecrivain.writerows(lignes)
    print(
        f"{len(tri)} questions de tri, {len(agregation)} d'agrégation, écrites dans {chemin.name}"
    )


if __name__ == "__main__":
    main()
