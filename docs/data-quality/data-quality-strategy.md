# Stratégie de qualité des données

## 1. Objectif

Ce document définit les principes de contrôle, de validation et de suivi de la qualité des données dans le projet **AWSD Humanitarian Incident Intelligence (AHII)**.

La qualité des données est essentielle pour garantir la fiabilité des transformations, des indicateurs et des analyses produites.

Les règles définitives seront établies après l'audit du dataset Global Security Incidents.

## 2. Principes fondamentaux

La stratégie repose sur les principes suivants :

- Fiabilité : les données doivent représenter correctement les informations de la source.
- Complétude : les champs nécessaires aux analyses doivent être suffisamment renseignés.
- Cohérence : les valeurs doivent respecter les règles métier et techniques.
- Unicité : les doublons doivent être identifiés et traités selon des règles documentées.
- Validité : les données doivent respecter les formats et domaines de valeurs attendus.
- Traçabilité : chaque transformation doit pouvoir être expliquée et reproduite.
- Actualité : les dates de publication et d'extraction doivent être suivies.

## 3. Dimensions de qualité

| Dimension | Description | Exemple de contrôle |
|---|---|---|
| Complétude | Présence des valeurs attendues | Détection des valeurs manquantes |
| Unicité | Absence de doublons non justifiés | Recherche de doublons |
| Validité | Respect des formats attendus | Validation des dates |
| Cohérence | Compatibilité entre plusieurs champs | Vérification des relations entre dates |
| Exactitude | Conformité avec la source de référence | Comparaison avec la source |
| Intégrité | Respect des relations et contraintes | Validation des identifiants |
| Actualité | Fraîcheur des données | Contrôle des dates d'extraction |

## 4. Contrôles par couche

### 4.1 Raw

Objectif : vérifier l'intégrité du fichier récupéré.

Contrôles prévus :

- Disponibilité de la ressource.
- Format du fichier.
- Taille du fichier.
- Encodage.
- Intégrité du téléchargement.
- Empreinte cryptographique.
- Date d'extraction.
- Conservation du fichier original.

Aucune transformation métier ne doit être effectuée dans cette couche.

### 4.2 Bronze

Objectif : vérifier la bonne ingestion des données.

Contrôles prévus :

- Lecture correcte du fichier.
- Cohérence entre les enregistrements extraits et chargés.
- Vérification des colonnes.
- Détection des erreurs de parsing.
- Traçabilité des lots d'ingestion.

### 4.3 Silver

Objectif : produire des données nettoyées et normalisées.

Contrôles prévus :

- Gestion des valeurs manquantes.
- Détection des doublons.
- Normalisation des formats.
- Validation des dates.
- Contrôle des types de données.
- Détection des valeurs aberrantes.
- Application des règles métier documentées.

### 4.4 Gold

Objectif : garantir la fiabilité des données analytiques.

Contrôles prévus :

- Validation des agrégations.
- Vérification des indicateurs.
- Cohérence des dimensions analytiques.
- Contrôle des relations entre tables.
- Réconciliation avec les données Silver.
- Validation des résultats destinés à Power BI.

## 5. Outils envisagés

| Outil | Utilisation |
|---|---|
| Pandas | Profilage et contrôles tabulaires |
| NumPy | Analyse numérique |
| Pandera | Validation des DataFrames |
| Pydantic | Validation des configurations et objets |
| Pytest | Tests automatisés |
| SQLAlchemy | Contrôles et interactions avec la base |
| MySQL 8.4 | Contraintes et intégrité des données |

## 6. Gestion des anomalies

Chaque anomalie devra être identifiée, classifiée et documentée.

Catégories envisagées :

- Erreur de structure.
- Valeur manquante.
- Valeur invalide.
- Doublon.
- Incohérence métier.
- Erreur de conversion.
- Échec d'ingestion.

Une anomalie ne doit pas être corrigée silencieusement.

Les corrections doivent être reproductibles et accompagnées d'une justification.

## 7. Indicateurs de qualité

Les métriques suivantes pourront être calculées lorsque le schéma réel sera connu :

- Taux de complétude.
- Taux de doublons.
- Taux de validité.
- Nombre d'anomalies.
- Nombre d'enregistrements rejetés.
- Nombre d'enregistrements corrigés.
- Taux de réussite des contrôles.

Les formules et seuils seront définis après le profilage initial.

## 8. Tests automatisés

Les contrôles seront organisés dans :

```text
tests/
├── unit/
├── integration/
└── data_quality/
```

Les tests devront couvrir les fonctions de validation, les transformations, les règles métier et les interactions avec la base de données.

## 9. Reporting de qualité

Chaque exécution du pipeline devra progressivement produire un rapport de qualité comprenant :

- Identifiant du lot.
- Source.
- Date d'exécution.
- Nombre d'enregistrements traités.
- Résultats des contrôles.
- Anomalies détectées.
- Nombre d'enregistrements acceptés et rejetés.
- Statut global du traitement.

## 10. État de la stratégie

Cette stratégie constitue le cadre initial du projet.

Les règles concrètes, les seuils, les contraintes et les schémas de validation seront déterminés à partir des résultats de l'audit du dataset HDX/AWSD.

Aucune règle métier ne doit être considérée comme définitive avant cette phase.