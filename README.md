# Prévision photovoltaïque et détection d'anomalies — Safi

Projet de Machine Learning (ENSIAS, Génie de la Data).

Le projet construit un système qui **prévoit** la production d'une installation photovoltaïque marocaine à partir de la météo, qui **reconnaît les journées types** et qui **repère les pannes**, à partir de mesures réelles d'une installation de 5,94 kWp à Safi.

## Équipe et répartition

Chaque membre mène un modèle supervisé et un modèle non supervisé.

| Membre | Supervisé | Non supervisé | Notebook |
|---|---|---|---|
| Ali KHARBOUCHE | Régression : prévoir la puissance produite | Clustering des journées types (K-Means, CAH) | `notebooks/02_prevision_clustering.ipynb` |
| Yasser EL-ABBADI | Classification : reconnaître une panne | Détection d'anomalies (Isolation Forest, LOF) | `notebooks/03_pannes_anomalies.ipynb` |
| Yasser OURAHOU | Classification : journée de faible production | DBSCAN et ACP | `notebooks/04_journees_dbscan_acp.ipynb` |

La préparation des données (`notebooks/01_preparation.ipynb`) est partagée : Ali (nettoyage et fusion), Yasser EL-ABBADI (étiquetage des pannes), Yasser OURAHOU (agrégation par journée et météo).

Le cahier des charges complet est dans `docs/cahier_des_charges.docx`.

## Données

- **Source principale** : [Mendeley Data — Data of three silicon-based PV technologies implemented in hot semi-arid climate](https://data.mendeley.com/datasets/b2s4ycc2gz/1) (DOI 10.17632/b2s4ycc2gz.1, licence CC BY 4.0). Bouton « Download All ».
- **Météo complémentaire (optionnel)** : [Open-Meteo Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api), Safi : latitude 32.3265, longitude -9.2634.

Les fichiers Excel ne sont **pas** versionnés sur GitHub : ils restent sur le Google Drive commun (voir `data/README.md`).

## Structure du dépôt

```
data/        lien vers les données (les gros fichiers restent sur le Drive)
notebooks/   un notebook par partie
app/         tableau de bord Django (une page par membre)
modeles/     modèles entraînés (joblib), chargés par le tableau de bord
rapport/     rapport et présentation
docs/        cahier des charges
```

## Installation

```bash
pip install -r requirements.txt
cd app
python manage.py runserver
```

Sur Google Colab : ouvrir le notebook depuis GitHub, puis monter le Drive pour accéder aux données.

Le tableau de bord s'ouvre ensuite sur http://127.0.0.1:8000. Chaque membre complète sa page dans `app/solaire/views.py` et `app/solaire/templates/solaire/`.

## Règles de travail sur GitHub

1. Ne jamais travailler directement sur `main`.
2. Chacun crée sa branche : `git checkout -b ali-prevision`, `yasser-e-pannes`, `yasser-o-journees`.
3. Commits courts avec un message clair : `git commit -m "Ajout modèle Random Forest"`.
4. Pour intégrer son travail : pousser la branche, ouvrir une **pull request**, la faire relire par un autre membre, puis fusionner.
5. Chaque matin : `git checkout main && git pull`, puis `git merge main` dans sa branche.
6. Les tâches sont suivies dans l'onglet **Issues** (une issue par tâche, assignée à son responsable).

## Citation des données

Id omar N., Boukhattem L., Oudrhiri Hassani F., Bennouna A., Oukennou A. (2020). *Data of three silicon-based PV technologies implemented in hot semi-arid climate*. Mendeley Data, V1. DOI : 10.17632/b2s4ycc2gz.1
