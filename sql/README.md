# SQL Database Management — AHII

## Objectif
Centraliser les scripts SQL du projet AWSD Humanitarian Incident Intelligence.

## Technologie principale
- MySQL 8.4 LTS
- SQLAlchemy
- PyMySQL

## Organisation

- ddl/ : création et évolution des structures.
- staging/ : opérations de staging.
- transformations/ : transformations SQL.
- marts/ : tables et vues analytiques.

## Architecture logique envisagée

- ahii_metadata : métadonnées et traçabilité.
- ahii_staging : données temporaires.
- ahii_core : données structurées.
- ahii_marts : données analytiques.

## Conventions

- snake_case pour les tables et colonnes.
- Clés primaires et étrangères explicites.
- Contraintes d'intégrité documentées.
- Scripts reproductibles et versionnés.
- Aucun identifiant ou mot de passe dans les scripts.

## État actuel

Le modèle physique sera conçu après l'audit des données HDX/AWSD et la validation du MCD, MLD et MPD.
