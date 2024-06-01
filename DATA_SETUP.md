# Configuration des Données

## Fichiers Volumineux

Ce projet utilise des fichiers de données et des modèles de machine learning qui sont trop volumineux pour être stockés directement sur GitHub :

### Données
- `data/recs2015_public_v4.csv` (18MB) - Dataset principal RECS 2015
- `data/codebook_publicv4.xlsx` (65KB) - Codebook des données

### Modèles Entraînés
- `models/KWH_model.pkl` (20MB) - Modèle pour l'électricité
- `models/NGXBTU_model.pkl` (18MB) - Modèle pour le gaz naturel
- `models/FOXBTU_model.pkl` (117KB) - Modèle pour le fioul
- `models/LPXBTU_model.pkl` (166KB) - Modèle pour le propane

## Comment Obtenir les Fichiers

### Option 1: Téléchargement Manuel
1. Téléchargez les fichiers depuis les liens fournis par l'auteur
2. Placez-les dans les dossiers appropriés :
   - Données dans `data/`
   - Modèles dans `models/`

### Option 2: Régénération des Modèles
Si vous avez accès au dataset RECS 2015, vous pouvez régénérer les modèles :

```bash
# Installer les dépendances
pip install -r requirements.txt

# Exécuter le script d'entraînement
python predictions.py
```

### Option 3: Utiliser le Script de Téléchargement
1. Modifiez `download_data.py` avec les vraies URLs de vos fichiers
2. Exécutez le script :
```bash
python download_data.py
```

## Structure Attendue

```
PFE/
├── data/
│   ├── recs2015_public_v4.csv
│   └── codebook_publicv4.xlsx
├── models/
│   ├── KWH_model.pkl
│   ├── NGXBTU_model.pkl
│   ├── FOXBTU_model.pkl
│   └── LPXBTU_model.pkl
└── ...
```

## Vérification

Pour vérifier que tous les fichiers sont présents :

```bash
python -c "
import os
files = [
    'data/recs2015_public_v4.csv',
    'data/codebook_publicv4.xlsx',
    'models/KWH_model.pkl',
    'models/NGXBTU_model.pkl',
    'models/FOXBTU_model.pkl',
    'models/LPXBTU_model.pkl'
]
missing = [f for f in files if not os.path.exists(f)]
if missing:
    print('Fichiers manquants:', missing)
else:
    print('✓ Tous les fichiers sont présents!')
"
```

## Support

Si vous avez des difficultés à obtenir les fichiers, contactez l'auteur du projet.
