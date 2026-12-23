"""Pages du tableau de bord. Une page par membre ; chacun complète la sienne.

Les modèles entraînés dans les notebooks sont enregistrés avec joblib dans le dossier
`modeles/` à la racine du projet, puis chargés ici pour afficher les résultats.
"""
from pathlib import Path

from django.shortcuts import render

RACINE = Path(__file__).resolve().parents[2]      # dossier du projet
DATA_DIR = RACINE / "data"
MODELES_DIR = RACINE / "modeles"


def accueil(request):
    return render(request, "solaire/accueil.html")


def prevision(request):
    # Responsable : Ali KHARBOUCHE
    # À compléter : charger le modèle de régression (joblib), afficher prévu vs réel, MAE, SHAP.
    contexte = {"responsable": "Ali KHARBOUCHE"}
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
