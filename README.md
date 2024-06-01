---

# Recommendation Chatbot for smart energy use

---

## Description du Projet

Ce projet est un chatbot de consommation d'énergie conçu pour fournir des recommandations détaillées et exploitables afin d'aider les utilisateurs à optimiser leur consommation d'énergie. Le chatbot analyse les modèles de consommation d'énergie actuels et fournit des recommandations personnalisées basées sur une analyse statistique. L'application est particulièrement adaptée aux résidents d'appartements dans les villes intelligentes.

## Fonctionnalités

- **Analyse de la Consommation d'Énergie** : Analyse de la consommation d'énergie actuelle d'une maison basée sur diverses métriques.
- **Recommandations Personnalisées** : Fournit des recommandations détaillées et pratiques pour optimiser la consommation d'énergie.
- **Comparaisons Statistiques** : Compare la consommation d'énergie d'une maison avec des maisons similaires et fournit des informations.
- **Interface Web Interactive** : Une interface web conviviale pour saisir l'ID de la maison et le type d'énergie et recevoir des recommandations.

## Structure du Projet

```
chatbot-consommation-energie/
│
├── templates/
│   └── index.html
├── static/
├── models/
│   ├── KWH_model.pkl
│   ├── NGXBTU_model.pkl
│   ├── FOXBTU_model.pkl
│   └── LPXBTU_model.pkl
├── data/
│   └── recs2015_public_v4.csv
└── app.py
└── README.me
```

## Pré-requis

- Python 3.8+
- Flask
- pandas
- scikit-learn
- transformers
- accelerate
- torch

## Installation et Configuration


1. **Créer et activer un environnement virtuel**

   ```sh
   python -m venv venv
   source venv/bin/activate  # Sur Windows utilisez `venv\Scripts\activate`
   ```

2. **Installer les packages requis**

   ```sh
   pip install Flask pandas scikit-learn transformers accelerate torch huggingface-cli
   ```
ou exécuter la commande suivante :    
```sh
   pip install -r requirements.txt
   ```

3. **Obtenir votre token d'acceès HuggingFace**

*HuggingFace* est une plateforme nous permettant de téleécharger le modèle de langage utilisé pour ce projet (`TinyLLama`). Afin de teéleécharger le modeèle depuis leur plateforme en ligne, il est neécessaire de renseigner un token d'acceès. Ce dernier peut être obtenu en suivant les instructions suivantes :

- Créez un compte ou connectez-vous à [HuggingFace](https://huggingface.co/).
   - Allez sur votre [page de tokens d'accès](https://huggingface.co/settings/tokens).
   - Cliquez sur "New token" pour créer un nouveau token d'accès avec des autorisations appropriées.
   - Copiez le token généré.
   - Exécutez la commande suivante et entrez votre token lorsqu'on vous le demande :
     ```sh
     huggingface-cli login
     ```

## Exécution de l'Application

1. **Exécuter l'application Flask**

   ```sh
   python app.py
   ```

2. **Accéder à l'application**

   Ouvrez votre navigateur web et allez sur `http://127.0.0.1:5000/`.

## Utilisation

1. **Entrer l'ID de la maison et sélectionner le type d'énergie**
2. **Cliquer sur "Obtenir une recommandation"**
3. **Recevoir des recommandations personnalisées et des informations**

## Exemple

### Entrée

- **ID de la maison** : 13471
- **Type d'énergie** : Électricité (KWH)

### Sortie

```
ID de la maison : 13471
Type d'énergie : KWH
Consommation actuelle : 9502.012 kWh
Consommation moyenne : 6835.394269503547 kWh
Écart type : 3819.2691281979273 kWh
25e centile : 3870.447 kWh
50e centile : 6092.279 kWh
75e centile : 8428.428 kWh
Consommation future prévue : 9496.669079999998 kWh
Cela représente 38.96% de plus que la consommation moyenne des maisons similaires.

Recommandation :
Pour atteindre une consommation d'énergie optimale, vous pouvez prendre les mesures suivantes :
1. Fixer un budget pour votre consommation d'énergie : Établissez une limite de dépenses pour la consommation d'énergie en fonction de votre utilisation énergétique et de la consommation future prévue.
2. Implémenter des appareils économes en énergie : Choisissez des appareils économes en énergie qui consomment moins d'énergie et ont une durée de vie plus longue.
3. Utiliser des stratégies d'économie d'énergie : Envisagez d'utiliser des stratégies d'économie d'énergie telles que l'extinction des lumières et des appareils électroniques lorsqu'ils ne sont pas utilisés, l'utilisation de thermostats programmables et le réglage des thermostats à une température plus élevée lorsqu'ils ne sont pas utilisés.
4. Surveiller et ajuster : Surveillez régulièrement votre consommation d'énergie et ajustez vos paramètres si nécessaire pour optimiser votre consommation d'énergie.
5. Éduquer et encourager : Éduquez et encouragez les utilisateurs à prendre des mesures pour économiser l'énergie. Fournissez des conseils et des ressources pour les aider à faire des choix éclairés concernant l'utilisation de l'énergie.
```

## Contribution

N'hésitez pas à ouvrir des issues ou à soumettre des pull requests pour toute amélioration ou nouvelle fonctionnalité.

## Licence

Ce projet est sous licence MIT - voir le fichier [LICENSE](LICENSE) pour plus de détails.

---
