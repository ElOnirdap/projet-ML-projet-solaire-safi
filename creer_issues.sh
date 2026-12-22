#!/usr/bin/env bash
# Crée les labels et les issues du projet sur GitHub.
# Prérequis : GitHub CLI installé (https://cli.github.com) et connecté (gh auth login).
# Usage : depuis le dossier du dépôt cloné, lancer  bash creer_issues.sh
# Remplacer les trois identifiants GitHub ci-dessous avant de lancer.

ALI="identifiant-github-ali"
YASSER_E="identifiant-github-yasser-elabbadi"
YASSER_O="identifiant-github-yasser-ourahou"

gh label create "supervisé" --color 1F77B4 --force
gh label create "non supervisé" --color 2CA02C --force
gh label create "données" --color 7F7F7F --force
gh label create "restitution" --color 9467BD --force

issue () { gh issue create --title "$1" --body "$2" --assignee "$3" --label "$4"; }

# Ali KHARBOUCHE
issue "J1 — Télécharger le dataset et dictionnaire des variables" "Télécharger depuis https://data.mendeley.com/datasets/b2s4ycc2gz/1, déposer sur le Drive, décrire chaque colonne." "$ALI" "données"
issue "J2 — Nettoyage, fusion et découpage chronologique" "Notebook 01_preparation, partie Ali." "$ALI" "données"
issue "J3 — Analyse exploratoire de la production" "Courbes par jour et par saison, lien ensoleillement-puissance." "$ALI" "données"
issue "J4 — Régression : linéaire, Ridge, KNN" "Notebook 02. Découpage chronologique, MAE, RMSE, R²." "$ALI" "supervisé"
issue "J5 — Régression : Random Forest, XGBoost" "Réglage par TimeSeriesSplit." "$ALI" "supervisé"
issue "J5 — Clustering K-Means et CAH des journées" "Choix de k, silhouette, interprétation." "$ALI" "non supervisé"
issue "J6 — SHAP et page Prévision" "Explication du meilleur modèle, page Streamlit Prévision." "$ALI" "restitution"

# Yasser EL-ABBADI
issue "J1 — Lire l'article et repérer les pannes" "Article : https://pmc.ncbi.nlm.nih.gov/articles/PMC7843394" "$YASSER_E" "données"
issue "J2 — Règle d'étiquetage des pannes" "Notebook 01_preparation, partie Yasser EL-ABBADI." "$YASSER_E" "données"
issue "J3 — Analyse exploratoire des pannes" "Fréquence, durée, moments des pannes." "$YASSER_E" "données"
issue "J4 — Classification : régression logistique, SVM" "Notebook 03. Pondération des classes." "$YASSER_E" "supervisé"
issue "J5 — Classification : Random Forest, XGBoost, SMOTE" "Rappel, précision, F1, PR-AUC." "$YASSER_E" "supervisé"
issue "J5 — Isolation Forest et LOF" "Détection sans étiquette, comparaison aux vraies pannes." "$YASSER_E" "non supervisé"
issue "J6 — SHAP et page Alertes" "Comparaison supervisé / non supervisé, page Streamlit Alertes." "$YASSER_E" "restitution"

# Yasser OURAHOU
issue "J1 — Météo Open-Meteo de Safi" "Latitude 32.3265, longitude -9.2634, juin 2016 à décembre 2018." "$YASSER_O" "données"
issue "J2 — Agrégation par journée et cible journée faible" "Notebook 01_preparation, partie Yasser OURAHOU." "$YASSER_O" "données"
issue "J3 — Analyse exploratoire des journées" "Distribution des journées, effet de la météo." "$YASSER_O" "données"
issue "J4 — Classification : arbre de décision, KNN" "Notebook 04." "$YASSER_O" "supervisé"
issue "J5 — Classification : Random Forest, XGBoost" "Rappel, précision, F1." "$YASSER_O" "supervisé"
issue "J5 — DBSCAN et ACP" "Projection 2D, comparaison avec les groupes K-Means." "$YASSER_O" "non supervisé"
issue "J6 — SHAP, page Journées types et assemblage Streamlit" "Page Streamlit Journées types, assemblage final." "$YASSER_O" "restitution"

echo "Issues créées."
