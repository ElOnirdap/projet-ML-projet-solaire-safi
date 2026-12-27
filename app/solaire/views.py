"""Pages du tableau de bord. Une page par membre ; chacun complète la sienne.

Les modèles entraînés dans les notebooks sont enregistrés avec joblib dans le dossier
`modeles/` à la racine du projet, puis chargés ici pour afficher les résultats.
"""
from pathlib import Path

import joblib
import pandas as pd
from django.shortcuts import render

RACINE = Path(__file__).resolve().parents[2]      # dossier du projet
DATA_DIR = RACINE / "data"
MODELES_DIR = RACINE / "modeles"
PUISSANCE_CRETE = 2040  # W, puissance maximale de l'installation
MOIS_FR = ["janv.", "févr.", "mars", "avr.", "mai", "juin",
           "juil.", "août", "sept.", "oct.", "nov.", "déc."]


def accueil(request):
    return render(request, "solaire/accueil.html")


# Le modèle est chargé une seule fois, puis gardé en mémoire
_modele_xgb = None

def charger_modele():
    global _modele_xgb
    if _modele_xgb is None:
        chemin = MODELES_DIR / "xgboost_msi.joblib"
        if chemin.exists():
            _modele_xgb = joblib.load(chemin)
    return _modele_xgb


def prevision(request):
    contexte = {}

    # Résultats des modèles : tableau + cartes du haut
    chemin = MODELES_DIR / "resultats_regression.csv"
    if chemin.exists():
        resultats = pd.read_csv(chemin).sort_values("mae").round(3).to_dict("records")
        meilleur = resultats[0]
        contexte.update({
            "resultats": resultats,
            "meilleur": meilleur,
            "nb_modeles": len(resultats),
            "r2_pct": int(round(meilleur["r2"] * 100)),       # 99 (texte de l'anneau)
            "anneau": int(round(meilleur["r2"] * 157)),       # longueur de l'arc colore
        })

    # Graphique prévu / réel : données de la période de test, découpées par semaine
    chemin_pred = MODELES_DIR / "predictions_test.csv"
    if chemin_pred.exists():
        pred = pd.read_csv(chemin_pred, parse_dates=["horodatage"])
        pred["semaine"] = pred["horodatage"].dt.to_period("W").dt.start_time
        graphique = {}
        for debut, groupe in pred.groupby("semaine"):
            libelle = f"Semaine du {debut.day} {MOIS_FR[debut.month - 1]} {debut.year}"
            graphique[libelle] = {
                "heures": groupe["horodatage"].dt.strftime("%d/%m %H:%M").tolist(),
                "reel": groupe["reel"].round(1).tolist(),
                "prevu": groupe["prevu"].round(1).tolist(),
            }
        contexte["graphique"] = graphique

    # Simulateur (valeurs par defaut = une journee de juin vers midi)
    champs = {"ensoleillement": "800", "temp_air": "25", "temp_panneau": "45",
              "heure_decimale": "12.5", "mois": "6"}
    valeurs = {nom: request.GET.get(nom, defaut) for nom, defaut in champs.items()}
    contexte["valeurs"] = valeurs

    if "ensoleillement" in request.GET:          # le formulaire a ete envoye
        paquet = charger_modele()
        if paquet is None:
            contexte["erreur"] = "Modèle introuvable : lance le notebook 02."
        else:
            try:
                ligne = pd.DataFrame([{nom: float(valeurs[nom]) for nom in paquet["variables"]}])
                prevue = max(float(paquet["modele"].predict(ligne)[0]), 0)
                contexte["prediction"] = round(prevue, 1)
                contexte["pourcentage"] = min(int(round(prevue / PUISSANCE_CRETE * 100)), 100)
            except ValueError:
                contexte["erreur"] = "Valeurs invalides : saisis des nombres."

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
