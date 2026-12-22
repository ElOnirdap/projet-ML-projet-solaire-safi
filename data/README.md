# Données

Les fichiers de données ne sont pas versionnés sur GitHub (trop lourds). Les notebooks fonctionnent dans les deux environnements.

## En local avec VS Code

1. Télécharger le dataset : https://data.mendeley.com/datasets/b2s4ycc2gz/1 (bouton « Download All »).
2. Décompresser le ZIP.
3. Copier `Raw Data/` et `Preprocessed Data.xlsx` dans `data/raw/` de ce projet.
4. Les données nettoyées produites par `01_preparation.ipynb` vont dans `data/clean/`.

```
data/
├── raw/
│   ├── Raw Data/
│   └── Preprocessed Data.xlsx
└── clean/
```

Ces fichiers sont ignorés par Git (voir `.gitignore`) : ils restent sur votre ordinateur.

## Sur Google Colab

Les mêmes fichiers sont dans le dossier Drive partagé `MyDrive/projet_ML_solaire/raw/`, et les données nettoyées dans `MyDrive/projet_ML_solaire/clean/`.

La première cellule de chaque notebook détecte automatiquement l'environnement et choisit le bon dossier (`DATA_DIR`).
