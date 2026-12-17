# Data Management — AHII

## Objectif
Organisation et gouvernance des données du projet AWSD Humanitarian Incident Intelligence.

## Architecture des données

- raw/ : fichiers téléchargés directement depuis HDX.
- bronze/ : données sources ingérées et tracées.
- silver/ : données nettoyées et normalisées.
- gold/ : données préparées pour les analyses.
- reference/ : référentiels et nomenclatures.

## Gouvernance

- Préserver les fichiers sources originaux.
- Calculer un checksum SHA-256 pour chaque téléchargement.
- Documenter la provenance et les dates d'ingestion.
- Ne jamais écraser silencieusement une extraction.
- Séparer les données brutes des données transformées.
- Contrôler la qualité avant chaque changement de couche.
- Ne jamais versionner de secrets dans Git.

## Source principale

Dataset : Global Security Incidents  
Dataset ID : 21dff2f8-dbeb-4391-9133-d521844e19a1  
Resource ID : 078496f9-d964-43c2-8116-4c04a1044502  
Fournisseur : Humanitarian Data Exchange (HDX).

Les règles définitives de conservation et de transformation seront établies après l'audit initial.
