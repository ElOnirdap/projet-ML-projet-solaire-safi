"""Pages du tableau de bord. Une page par membre ; chacun complète la sienne.

Les modèles entraînés dans les notebooks sont enregistrés avec joblib dans le dossier
`modeles/` à la racine du projet, puis chargés ici pour afficher les résultats.
"""
from pathlib import Path

import pandas as pd
from django.shortcuts import render

RACINE = Path(__file__).resolve().parents[2]      # dossier du projet
DATA_DIR = RACINE / "data"
MODELES_DIR = RACINE / "modeles"


def accueil(request):
    return render(request, "solaire/accueil.html")


def prevision(request):
    # Responsable : Ali KHARBOUCHE
    contexte = {"responsable": "Ali KHARBOUCHE"}

    # Bloc 1 : tableau des résultats des modèles (trié du meilleur au moins bon)
    chemin = MODELES_DIR / "resultats_regression.csv"
    if chemin.exists():
        resultats = pd.read_csv(chemin).sort_values("mae").round(3)
        contexte["resultats"] = resultats.to_dict("records")

    return render(request, "solaire/prevision.html", contexte)


def alertes(request):
    # Responsable : Yasser EL-ABBADI
    # À compléter : alertes de panne, détection supervisée vs Isolation Forest, SHAP.
    contexte = {"responsable": "Yasser EL-ABBADI"}
    return render(request, "solaire/alertes.html", contexte)


def journees(request):
    # Responsable : Yasser OURAHOU
    # À compléter : journées types (K-Means, DBSCAN), projection ACP, risque de journée faible.
    contexte = {"responsable": "Yasser OURAHOU"}
    return render(request, "solaire/journees.html", contexte)
