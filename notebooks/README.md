# Notebooks - Exploration et analyse des données

## 1. Objectif

Ce répertoire accueille les notebooks Jupyter utilisés pour l'exploration, le profilage et les expérimentations analytiques du projet **AWSD Humanitarian Incident Intelligence (AHII)**.

Les notebooks servent principalement à l'investigation et à la validation des hypothèses.

Ils ne doivent pas devenir le mécanisme principal d'exécution du pipeline de production.

## 2. Utilisations prévues

Les notebooks pourront couvrir :

- Exploration initiale du dataset HDX/AWSD.
- Analyse de la structure des données.
- Profilage statistique.
- Analyse des valeurs manquantes.
- Détection des doublons.
- Étude des distributions.
- Visualisations exploratoires.
- Vérification des hypothèses métier.
- Exploration des indicateurs analytiques.

## 3. Organisation recommandée

```text
notebooks/
├── 01_source_discovery.ipynb
├── 02_initial_data_profiling.ipynb
├── 03_data_quality_analysis.ipynb
├── 04_data_exploration.ipynb
├── 05_analytical_indicators.ipynb
└── README.md
```

Cette structure est indicative. Les notebooks seront créés en fonction des besoins réels du projet.

## 4. Conventions de travail

Chaque notebook devra :

- Avoir un objectif clairement défini.
- Être organisé en sections Markdown.
- Utiliser des chemins relatifs ou une configuration centralisée.
- Éviter les secrets et les identifiants en clair.
- Présenter les résultats importants.
- Documenter les hypothèses et les limites.
- Être reproductible autant que possible.

## 5. Séparation exploration et production

Les notebooks sont réservés à l'exploration et aux expérimentations.

Lorsqu'une transformation ou une règle métier est validée, son implémentation doit être intégrée dans les modules Python appropriés de `src/ahii/`.

Les notebooks ne doivent pas remplacer :

- Les modules d'ingestion.
- Les fonctions de nettoyage.
- Les transformations du pipeline.
- Les tests automatisés.
- Les scripts d'exécution.

## 6. Gestion des données

Les notebooks ne doivent pas embarquer inutilement de copies volumineuses de données.

Les résultats sensibles, les sorties trop volumineuses et les fichiers temporaires doivent être exclus du dépôt Git.

## 7. État actuel

Les notebooks seront développés à partir de la phase de découverte des données.

Le premier notebook devra notamment permettre de documenter la structure réelle de la ressource Global Security Incidents, sans présumer de ses colonnes ou de ses volumes.