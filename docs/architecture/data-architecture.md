# Architecture technique — AWSD Humanitarian Incident Intelligence

**Projet :** AWSD Humanitarian Incident Intelligence (AHII)  
**Version :** 1.0  
**Statut :** Architecture initiale  
**Langage principal :** Python 3.13  
**Base de données cible :** MySQL 8.4 LTS

---

## 1. Introduction

Ce document définit l'architecture technique de la plateforme AWSD Humanitarian Incident Intelligence.

L'objectif est de concevoir une infrastructure de traitement de données permettant de collecter, contrôler, transformer, stocker et exploiter les données de l'Aid Worker Security Database (AWSD), distribuées par Humanitarian Data Exchange (HDX).

L'architecture privilégie :

- La modularité.
- La séparation des responsabilités.
- La reproductibilité des traitements.
- La traçabilité des données.
- La qualité des données.
- La maintenabilité.
- L'évolutivité.

## 2. Architecture générale

AHII adopte une architecture Data Engineering multicouche.

### Flux général

HDX API / CSV  
↓  
Data Ingestion Layer  
↓  
Bronze Layer  
↓  
Data Validation & Transformation  
↓  
Silver Layer  
↓  
Data Modeling & Analytics  
↓  
Gold Layer  
↓  
Analytics & Reporting

### Responsabilités des composants

| Composant | Responsabilité |
|---|---|
| HDX Connector | Communication avec l'API HDX |
| Ingestion Engine | Extraction et téléchargement |
| Data Profiler | Exploration et profilage |
| Validation Engine | Contrôles de qualité |
| Transformation Engine | Nettoyage et normalisation |
| Database Layer | Persistance relationnelle |
| Analytics Engine | Calcul des indicateurs |
| Logging System | Traçabilité des traitements |

## 3. Architecture des données

### 3.1 Bronze Layer

La couche Bronze conserve les données sources dans leur format d'origine.

Responsabilités :

- Stocker les fichiers CSV téléchargés.
- Conserver les métadonnées de collecte.
- Enregistrer la date d'ingestion.
- Calculer une empreinte SHA-256.
- Conserver la provenance des ressources.
- Permettre la reproduction des traitements.

Format principal : CSV.

Aucune transformation métier ne doit être appliquée à cette couche.

### 3.2 Silver Layer

La couche Silver contient les données nettoyées et standardisées.

Responsabilités :

- Normaliser les noms de colonnes.
- Convertir les types de données.
- Standardiser les dates.
- Identifier les valeurs manquantes.
- Détecter les doublons.
- Appliquer les règles de validation.
- Documenter les corrections.

Format cible : CSV ou Parquet selon les besoins.

### 3.3 Gold Layer

La couche Gold contient les données préparées pour l'exploitation analytique.

Responsabilités :

- Construire les agrégations.
- Préparer les dimensions analytiques.
- Calculer les indicateurs.
- Faciliter les analyses temporelles.
- Préparer les données géographiques.
- Alimenter les outils de visualisation.

Format cible : tables relationnelles MySQL et éventuellement fichiers Parquet.

## 4. Architecture d'ingestion

### 4.1 Source

La source principale est la ressource Global Security Incidents publiée sur HDX.

Dataset ID :

`21dff2f8-dbeb-4391-9133-d521844e19a1`

Resource ID :

`078496f9-d964-43c2-8116-4c04a1044502`

Endpoint Datastore :

`https://data.humdata.org/api/action/datastore_search`

URL de téléchargement :

`https://data.humdata.org/dataset/21dff2f8-dbeb-4391-9133-d521844e19a1/resource/078496f9-d964-43c2-8116-4c04a1044502/download/global-security-incidents`

---

### 4.1.1 Références des endpoints HDX

| Type | URL |
|---|---|
| API Datastore principale | https://data.humdata.org/api/action/datastore_search |
| API Datastore localisée ES | https://data.humdata.org/es/api/action/datastore_search |
| Téléchargement CSV | https://data.humdata.org/dataset/21dff2f8-dbeb-4391-9133-d521844e19a1/resource/078496f9-d964-43c2-8116-4c04a1044502/download/global-security-incidents |

Paramètres Datastore :

- resource_id : 078496f9-d964-43c2-8116-4c04a1044502
- limit : nombre maximal d'enregistrements retournés.
- offset : position de départ pour la pagination.

La disponibilité, l'équivalence fonctionnelle et le comportement des deux endpoints API seront vérifiés pendant la phase de découverte.


### 4.2 HDX Client

Module :

`src/ahii/ingestion/hdx_client.py`

Responsabilités :

- Construire les requêtes HTTP.
- Gérer les paramètres de requête.
- Contrôler les réponses HTTP.
- Gérer les délais d'attente.
- Appliquer une stratégie de nouvelle tentative.
- Interpréter les réponses JSON.

### 4.3 Download Engine

Module :

`src/ahii/ingestion/download.py`

Responsabilités :

- Télécharger les fichiers CSV.
- Vérifier le code HTTP.
- Vérifier la présence du fichier.
- Calculer le checksum SHA-256.
- Enregistrer les métadonnées.
- Prévenir les téléchargements incomplets.

### 4.4 Ingestion metadata

Chaque exécution devra pouvoir enregistrer :

- L'identifiant de la ressource.
- L'URL source.
- La date de téléchargement.
- Le nom du fichier.
- La taille du fichier.
- Le checksum.
- Le statut de l'ingestion.
- La version ou date de modification publiée par HDX.

## 5. Architecture applicative Python

Le code est organisé selon une architecture modulaire.

| Module | Responsabilité |
|---|---|
| `config/` | Configuration et paramètres |
| `ingestion/` | Extraction des données HDX |
| `audit/` | Profilage et audit |
| `transformations/` | Nettoyage et normalisation |
| `database/` | Connexion et persistance |
| `pipelines/` | Coordination des traitements |
| `analytics/` | Calcul des indicateurs |
| `utils/` | Fonctions transversales |

Les modules doivent rester indépendants autant que possible.

Les dépendances doivent être injectées lorsque cela améliore la testabilité.

## 6. Architecture de base de données

### 6.1 Système retenu

MySQL 8.4 LTS.

Le système relationnel assurera la conservation structurée des données préparées et des résultats analytiques.

### 6.2 Schémas logiques envisagés

| Schéma logique | Responsabilité |
|---|---|
| `ahii_metadata` | Métadonnées et provenance |
| `ahii_staging` | Données temporaires d'ingestion |
| `ahii_core` | Données normalisées |
| `ahii_marts` | Données analytiques |

Ces schémas représentent une séparation logique cible. Leur implémentation physique sera décidée après l'audit et la conception du modèle relationnel.

### 6.3 Modélisation

Le modèle de données sera conçu après identification des colonnes réelles.

Les livrables comprendront :

- Modèle conceptuel de données (MCD).
- Modèle logique de données (MLD).
- Modèle physique de données (MPD).
- Scripts de création des tables.
- Contraintes d'intégrité.
- Index adaptés aux requêtes.

Aucune structure métier ne sera supposée avant l'inspection du dataset.

## 7. Qualité des données

La qualité sera contrôlée à plusieurs niveaux.

### Contrôles structurels

- Présence des colonnes attendues.
- Cohérence du schéma.
- Validation des types.
- Détection des colonnes inconnues.

### Contrôles d'intégrité

- Unicité des identifiants lorsqu'ils existent.
- Cohérence des relations.
- Détection des doublons.
- Validation des champs obligatoires.

### Contrôles métier

- Validité des dates.
- Cohérence des catégories.
- Cohérence des informations géographiques.
- Détection des valeurs aberrantes.

Les règles métier seront documentées dans le dictionnaire de données.

## 8. Gestion des erreurs et observabilité

Le système devra enregistrer les événements importants.

Catégories :

- Erreurs réseau.
- Erreurs HTTP.
- Erreurs de lecture CSV.
- Erreurs de validation.
- Erreurs de transformation.
- Erreurs de connexion à la base.
- Échecs de pipeline.

Chaque exécution devra disposer d'un identifiant permettant de relier les opérations d'ingestion, de transformation et de chargement.

Les journaux ne devront pas contenir de secrets ni de données sensibles inutilement.

## 9. Sécurité et gouvernance

Principes retenus :

- Gestion des secrets par variables d'environnement.
- Absence de mots de passe dans le code source.
- Exclusion des fichiers `.env` de Git.
- Validation des entrées externes.
- Conservation de la provenance.
- Respect des conditions de diffusion de HDX et AWSD.
- Contrôle des accès à la base de données.
- Sauvegarde des données importantes.

## 10. Stratégie de tests

Les tests seront répartis en quatre catégories :

| Catégorie | Objectif |
|---|---|
| Unit tests | Tester chaque composant isolément |
| Integration tests | Tester les interactions entre composants |
| Data quality tests | Vérifier les règles de qualité |
| End-to-end tests | Vérifier le pipeline complet |

Pytest sera utilisé pour automatiser les tests.

Les tests devront utiliser des données synthétiques ou des fixtures contrôlées lorsque cela est possible.

## 11. Évolutivité

L'architecture pourra évoluer vers :

- Docker pour la conteneurisation.
- Apache Airflow ou Prefect pour l'orchestration.
- Parquet pour les traitements analytiques.
- Power BI pour la visualisation.
- API FastAPI pour exposer les indicateurs.
- Un stockage objet pour les volumes de données plus importants.

Ces évolutions ne sont pas des prérequis à la première version.

## 12. Décisions architecturales

| Décision | Choix | Justification |
|---|---|---|
| Langage | Python 3.13 | Écosystème Data Engineering |
| Ingestion | HDX CKAN API | Accès aux données publiées |
| Traitement | Pandas / NumPy | Manipulation et analyse |
| Validation | Pandera / Pydantic | Qualité et validation |
| Base de données | MySQL 8.4 LTS | Stockage relationnel |
| ORM | SQLAlchemy | Abstraction SQL |
| Architecture | Bronze / Silver / Gold | Séparation des traitements |
| Tests | Pytest | Automatisation |
| Versioning | Git | Historique et collaboration |

## 13. Conclusion

Cette architecture constitue la fondation technique de la plateforme AHII.

Elle définit les responsabilités des composants, le flux de données, les principes de stockage et les mécanismes de qualité.

Les détails du modèle physique, les règles métier et les indicateurs seront définis à partir des résultats de l'audit initial de la ressource AWSD.

---

**Document :** Architecture technique AHII  
**Version :** 1.0  
**Mainteneur :** FullStackFlow-dev