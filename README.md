# AWSD Humanitarian Incident Intelligence (AHII)

**Plateforme de Data Engineering et d'intelligence analytique dédiée aux incidents de sécurité affectant les travailleurs humanitaires à l'échelle mondiale.**

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-8.4-4479A1?logo=mysql&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-150458?logo=pandas)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)

---

## 1. Présentation du projet

**AWSD Humanitarian Incident Intelligence (AHII)** est un projet d'ingénierie de données consacré à la collecte, à la préparation, à la structuration et à l'analyse de données relatives aux incidents de sécurité impliquant des travailleurs humanitaires.

Le projet exploite les données de l'**Aid Worker Security Database (AWSD)**, accessibles via la plateforme Humanitarian Data Exchange (HDX).

L'objectif est de concevoir une architecture de données robuste, évolutive et reproductible, permettant de transformer des données brutes en informations structurées et exploitables.

Le projet suit une approche Data Engineering organisée autour des couches Bronze, Silver et Gold.

## 2. Objectifs

### Objectifs techniques

- Concevoir un système d'ingestion de données depuis les API HDX.
- Développer des pipelines ETL/ELT avec Python.
- Mettre en œuvre des contrôles de qualité des données.
- Construire une architecture de données multicouche.
- Concevoir un modèle relationnel avec MySQL.
- Assurer la traçabilité des opérations d'ingestion et de transformation.
- Développer des traitements reproductibles et testables.
- Préparer les données pour l'analyse décisionnelle.

### Objectifs analytiques

- Étudier les tendances temporelles des incidents.
- Explorer leur répartition géographique.
- Analyser les catégories d'incidents disponibles dans la source.
- Construire des indicateurs statistiques fiables.
- Préparer les données pour des tableaux de bord analytiques.

Les analyses seront limitées aux informations effectivement disponibles et documentées dans le dataset.

## 3. Contexte métier

Les travailleurs humanitaires interviennent dans des environnements parfois caractérisés par des risques sécuritaires importants.

L'AWSD constitue une source de référence pour documenter les incidents majeurs impliquant des actes délibérés de violence affectant les travailleurs humanitaires.

AHII vise à structurer ces informations pour faciliter leur exploration statistique et analytique.

Le projet n'a pas vocation à fournir des évaluations opérationnelles de sécurité ni des prédictions de menaces individuelles.

## 4. Sources de données

### Source principale

**Aid Worker Security Database (AWSD)**

Plateforme de distribution : Humanitarian Data Exchange (HDX).

| Propriété | Information |
|---|---|
| Dataset | Global security incidents |
| Organisation / source | Aid Worker Security Database |
| Plateforme | HDX |
| Format | CSV |
| Resource ID | `078496f9-d964-43c2-8116-4c04a1044502` |
| Dataset ID | `21dff2f8-dbeb-4391-9133-d521844e19a1` |
| API | HDX CKAN Datastore API |
| Ressource | Global security incidents |

**Liens utiles :**

- [Dataset HDX](https://data.humdata.org/dataset/21dff2f8-dbeb-4391-9133-d521844e19a1)
- [Ressource Global Security Incidents](https://data.humdata.org/dataset/21dff2f8-dbeb-4391-9133-d521844e19a1/resource/078496f9-d964-43c2-8116-4c04a1044502)
- [Documentation HDX](https://docs.humdata.org/)

Les descriptions détaillées des incidents doivent être consultées auprès de la source AWSD, conformément aux indications du fournisseur.

## 5. Architecture Data Engineering

L'architecture cible repose sur une organisation en trois couches.

### Bronze — Raw Data

Conservation des données sources dans leur état initial.

Responsabilités :
- Acquisition des fichiers.
- Conservation des données originales.
- Traçabilité des téléchargements.
- Enregistrement des métadonnées d'ingestion.

### Silver — Cleaned Data

Préparation et standardisation des données.

Responsabilités :
- Nettoyage des valeurs.
- Gestion des valeurs manquantes.
- Normalisation des formats.
- Contrôle des doublons.
- Validation des types de données.
- Application des règles de qualité.

### Gold — Analytics Data

Préparation des données pour les analyses.

Responsabilités :
- Modélisation analytique.
- Agrégations statistiques.
- Construction des indicateurs.
- Préparation des tables destinées aux visualisations.

## 6. Stack technologique

| Domaine | Technologies |
|---|---|
| Langage | Python 3.13 |
| Extraction | Requests |
| Manipulation | Pandas, NumPy |
| Validation | Pandera, Pydantic |
| Base de données | MySQL 8.4 LTS |
| ORM | SQLAlchemy |
| Connectivité MySQL | PyMySQL |
| Configuration | python-dotenv, pydantic-settings |
| Logging | Structlog |
| CLI | Typer, Rich |
| Tests | Pytest |
| Qualité du code | Ruff, Mypy |
| Versioning | Git, GitHub |
| Conteneurisation prévue | Docker |
| Orchestration envisagée | Apache Airflow ou Prefect |

Les technologies d'orchestration et de déploiement seront intégrées dans les phases ultérieures.

## 7. Structure du dépôt

```text
AWSD-Humanitarian-Incident-Intelligence/
│
├── .github/
│   └── workflows/
│
├── config/
├── data/
│   ├── raw/
│   ├── bronze/
│   ├── silver/
│   ├── gold/
│   └── reference/
│
├── docs/
│   ├── architecture/
│   ├── data-dictionary/
│   ├── data-quality/
│   ├── decisions/
│   └── project-roadmap.md
│
├── notebooks/
├── scripts/
│
├── sql/
│   ├── ddl/
│   ├── staging/
│   ├── transformations/
│   └── marts/
│
├── src/
│   └── ahii/
│       ├── config/
│       ├── ingestion/
│       ├── audit/
│       ├── transformations/
│       ├── database/
│       ├── pipelines/
│       ├── analytics/
│       └── utils/
│
├── tests/
│   ├── unit/
│   ├── integration/
│   └── data_quality/
│
├── .env.example
├── .gitignore
├── .python-version
├── pyproject.toml
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## 8. Installation et configuration

### Prérequis

- Windows 11 ou environnement compatible.
- Python 3.13.
- Git.
- MySQL 8.4 LTS pour les phases nécessitant la persistance relationnelle.

### Cloner le dépôt

```powershell
git clone https://github.com/FullStackFlow-dev/AWSD-Humanitarian-Incident-Intelligence.git

cd AWSD-Humanitarian-Incident-Intelligence
```

### Créer l'environnement virtuel

```powershell
py -3.13 -m venv .venv
```

### Activer l'environnement

```powershell
.\.venv\Scripts\Activate.ps1
```

### Installer les dépendances

```powershell
python -m pip install --upgrade pip

pip install -r requirements-dev.txt

pip install -e .
```

### Configuration des variables d'environnement

Créer un fichier `.env` à partir de `.env.example`.

Renseigner les paramètres nécessaires à l'environnement local. Ne jamais publier de mots de passe ou de secrets dans GitHub.

## 9. Pipeline de données

Le workflow cible comprend les étapes suivantes :

1. Découverte et identification des ressources HDX.
2. Extraction des métadonnées.
3. Téléchargement du dataset.
4. Profilage et audit initial.
5. Validation de la structure.
6. Ingestion dans la couche Bronze.
7. Nettoyage et normalisation vers Silver.
8. Modélisation et chargement des données analytiques dans Gold.
9. Publication des indicateurs.

Les étapes seront développées et validées progressivement.

## 10. Stratégie de qualité des données

Les contrôles envisagés comprennent :

- Complétude des champs.
- Unicité des enregistrements.
- Validité des formats.
- Cohérence temporelle.
- Cohérence des catégories.
- Intégrité des clés.
- Détection des anomalies.
- Traçabilité des corrections.

Les règles définitives seront définies après inspection du schéma réel de la ressource.

## 11. Architecture de base de données

MySQL 8.4 LTS est retenu comme système relationnel principal.

Le modèle physique sera conçu après l'audit initial, afin d'éviter de créer des tables ou des relations sur la base de colonnes supposées.

Les livrables prévus comprennent :

- Modèle conceptuel de données.
- Modèle logique de données.
- Modèle physique de données.
- Scripts DDL.
- Contraintes et index.
- Modèle analytique.

## 12. Tests et validation

Le projet utilisera Pytest pour :

- Tester les composants d'ingestion.
- Vérifier les transformations.
- Valider les règles de qualité.
- Tester les interactions avec la base de données.
- Contrôler la reproductibilité des traitements.

Ruff et Mypy contribueront à la qualité et à la maintenabilité du code.

## 13. Feuille de route

| Phase | Description | Statut |
|---|---|---|
| 01 | Fondation technique et structure du projet | En cours |
| 02 | Découverte et audit initial HDX/AWSD | À venir |
| 03 | Développement de l'ingestion | À venir |
| 04 | Qualité et transformations | À venir |
| 05 | Architecture et modélisation MySQL | À venir |
| 06 | Analytics et indicateurs | À venir |
| 07 | Automatisation et orchestration | À venir |
| 08 | Tests avancés et déploiement | À venir |

## 14. Gouvernance et utilisation responsable

Le projet respecte les principes suivants :

- Attribution des sources de données.
- Conservation de la provenance des informations.
- Documentation des transformations.
- Protection des informations sensibles.
- Respect des conditions de diffusion de la source.
- Distinction entre faits documentés et interprétations analytiques.

Les fichiers bruts et les données dérivées ne seront pas publiés automatiquement dans le dépôt.

## 15. Limitations

La qualité et la portée des analyses dépendent de la disponibilité, de la couverture et de la qualité des données publiées par la source.

Les données ne représentent pas nécessairement la totalité des incidents survenus dans le monde.

Les résultats statistiques ne doivent pas être interprétés comme des mesures exhaustives du risque sécuritaire.

## 16. Licence

La licence définitive sera déterminée avant la publication publique du dépôt, en tenant compte des conditions applicables au code et aux données sources.

## 17. Auteur et organisation

**Merph-dev — FullStackFlow-dev**

Projet destiné à l'apprentissage, à l'ingénierie logicielle, à l'expérimentation Data Engineering et à la constitution d'un portfolio technique professionnel.

GitHub : https://github.com/FullStackFlow-dev

---

*AWSD Humanitarian Incident Intelligence — Data Engineering for Humanitarian Data.*
