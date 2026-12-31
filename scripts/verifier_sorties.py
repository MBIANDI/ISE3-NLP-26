"""Échoue si un notebook de `notebooks/` contient des sorties (elles peuvent contenir le corpus)."""

import json
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent


def notebooks_avec_sorties(dossier: Path) -> list[Path]:
    fautifs = []
    for chemin in sorted(dossier.rglob("*.ipynb")):
        if ".ipynb_checkpoints" in chemin.parts:
            continue
        notebook = json.loads(chemin.read_text(encoding="utf-8"))
        if any(
            cellule.get("outputs")
            for cellule in notebook.get("cells", [])
            if cellule.get("cell_type") == "code"
        ):
            fautifs.append(chemin)
    return fautifs


def main() -> int:
    fautifs = notebooks_avec_sorties(RACINE / "notebooks")
    for chemin in fautifs:
        print(f"Sorties présentes : {chemin.relative_to(RACINE)}")
    if fautifs:
        print("Videz les sorties : Edit > Clear Outputs of All Cells, puis enregistrez.")
        return 1
    print("Aucune sortie dans les notebooks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
