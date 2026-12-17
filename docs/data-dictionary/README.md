# Dictionnaire de données

## 1. Objectif

Le dictionnaire de données centralise la définition technique et métier des champs utilisés dans le projet **AWSD Humanitarian Incident Intelligence (AHII)**.

Il constitue une référence commune pour les développements Python, la modélisation MySQL et les analyses Power BI.

## 2. Périmètre

Le dictionnaire couvrira progressivement :

- Les champs de la source HDX/AWSD.
- Les champs des données Bronze.
- Les champs normalisés de la couche Silver.
- Les attributs des tables analytiques Gold.
- Les dimensions et mesures utilisées dans Power BI.

## 3. Structure d'une définition

Chaque champ devra être documenté avec les informations disponibles suivantes :

| Attribut | Description |
|---|---|
| Nom technique | Nom exact du champ |
| Nom métier | Désignation compréhensible |
| Description | Signification du champ |
| Source | Origine de l'information |
| Type source | Type constaté dans la source |
| Type cible | Type retenu dans le modèle |
| Nullable | Possibilité d'une valeur NULL |
| Règle de validation | Contrôles applicables |
| Transformation | Règle de transformation éventuelle |
| Sensibilité | Classification si applicable |
| Exemple | Exemple non sensible |

## 4. Règles de documentation

- Conserver les noms exacts des champs sources.
- Distinguer les noms sources des noms normalisés.
- Documenter les changements de types.
- Justifier les renommages.
- Décrire les règles de gestion des valeurs manquantes.
- Identifier les champs utilisés dans les relations.
- Documenter les changements de schéma entre les versions.

## 5. Modèle de documentation

| Nom source | Nom cible | Type source | Type cible | Description | Transformation |
|---|---|---|---|---|---|
| À déterminer | À déterminer | À déterminer | À déterminer | À documenter | À définir |

Ce tableau est un modèle de travail et ne représente pas le schéma réel du dataset.

## 6. Versions du dictionnaire

Chaque version devra être associée à une version du schéma ou du dataset.

Les changements importants devront être documentés :

- Ajout d'un champ.
- Suppression d'un champ.
- Modification d'un type.
- Modification d'une règle métier.
- Modification d'une transformation.
- Modification de la classification d'une donnée.

## 7. Source de référence

Dataset : Global Security Incidents.

- Dataset ID : `21dff2f8-dbeb-4391-9133-d521844e19a1`
- Resource ID : `078496f9-d964-43c2-8116-4c04a1044502`
- Fournisseur : Humanitarian Data Exchange (HDX)
- Organisation de référence : Aid Worker Security Database (AWSD)

## 8. État actuel

Le dictionnaire détaillé sera construit après le téléchargement et le profilage du fichier source.

Aucun champ métier n'est déclaré ici avant vérification de sa présence et de sa signification réelle.