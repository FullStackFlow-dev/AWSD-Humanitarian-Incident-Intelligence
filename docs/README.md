# Organisation et gouvernance des données

## 1. Objectif

Ce répertoire centralise les données utilisées et produites par le projet **AWSD Humanitarian Incident Intelligence (AHII)**.

Il applique une organisation inspirée de l'architecture Medallion afin de séparer les données sources, les données préparées et les données destinées à l'analyse.

## 2. Organisation des répertoires

```text
data/
├── raw/
├── bronze/
├── silver/
├── gold/
├── reference/
└── README.md
```

| Répertoire | Responsabilité |
|---|---|
| `raw/` | Fichiers récupérés directement depuis les sources externes. |
| `bronze/` | Données ingérées et conservées dans leur représentation initiale exploitable. |
| `silver/` | Données nettoyées, normalisées et validées. |
| `gold/` | Données agrégées et préparées pour les analyses métier. |
| `reference/` | Référentiels, nomenclatures et données de correspondance. |

## 3. Principes de gouvernance

Les règles suivantes s'appliquent à l'ensemble du projet :

- Préserver les fichiers sources sans modification.
- Ne jamais écraser une extraction précédente sans justification documentée.
- Séparer les données brutes des données transformées.
- Documenter les transformations appliquées.
- Assurer la traçabilité entre les différentes couches.
- Contrôler la qualité avant le passage d'une couche à une autre.
- Éviter toute exposition involontaire de données sensibles.

## 4. Convention de nommage

Les fichiers doivent utiliser des noms explicites et cohérents.

Convention recommandée :

```text
{source}_{dataset}_{layer}_{YYYYMMDD}_{version}.{extension}
```

Exemple :

```text
hdx_awsd_incidents_raw_20261217_v001.csv
```

Cette convention constitue une recommandation. Elle pourra être adaptée après l'audit de la source réelle.

## 5. Conservation et versionnement

Les fichiers de données volumineux ou reproductibles ne doivent pas être versionnés automatiquement dans Git.

Le dépôt Git doit principalement conserver :

- Les scripts d'ingestion et de transformation.
- Les schémas et contrats de données.
- Les dictionnaires de données.
- Les règles de qualité.
- Les métadonnées non sensibles.
- Les documentations techniques.

Les fichiers bruts et intermédiaires doivent être gérés dans un espace de stockage adapté.

## 6. Traçabilité

Chaque extraction devra permettre de retrouver, lorsque les informations sont disponibles :

- La source d'origine.
- L'identifiant de la ressource.
- La date et l'heure d'extraction.
- Le nom du fichier.
- Le format.
- Le nombre d'enregistrements.
- Le résultat des contrôles de qualité.
- La version du processus d'ingestion.

## 7. Règles de sécurité

- Ne jamais stocker de secrets ou de mots de passe dans les fichiers de données.
- Ne pas versionner les fichiers `.env`.
- Ne pas publier de données dont la diffusion n'est pas autorisée.
- Vérifier les conditions d'utilisation de chaque source.
- Limiter les accès aux données selon les besoins du projet.

## 8. État actuel

L'organisation des couches est définie au niveau architectural.

Les formats définitifs, les règles de conservation, les volumes et les stratégies de partitionnement seront confirmés après la phase de découverte et de profilage des données HDX/AWSD.