# Données

Les fichiers de données ne sont pas versionnés (trop lourds). Ils sont sur le Google Drive commun du groupe.

1. Télécharger le dataset : https://data.mendeley.com/datasets/b2s4ycc2gz/1 (bouton « Download All »).
2. Décompresser le ZIP.
3. Déposer les fichiers Excel dans le dossier Drive `MyDrive/projet_ML_solaire/raw/`.
4. Les données nettoyées produites par `01_preparation.ipynb` vont dans `MyDrive/projet_ML_solaire/clean/`.

Dans Colab :

```python
from google.colab import drive
drive.mount('/content/drive')
DATA_DIR = '/content/drive/MyDrive/projet_ML_solaire'
```

Pour travailler en local, copier les fichiers dans ce dossier `data/` : ils sont ignorés par Git (voir `.gitignore`).
