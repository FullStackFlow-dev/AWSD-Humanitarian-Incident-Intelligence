# Feuille de route — AWSD Humanitarian Incident Intelligence

**Projet :** AWSD Humanitarian Incident Intelligence (AHII)  
**Version :** 1.0  
**Statut global :** En développement  
**Mainteneur :** FullStackFlow-dev(Merphy - Mademba)

---

## 1. Vision du projet

Développer une plateforme de Data Engineering permettant de collecter, contrôler, transformer, stocker et analyser les données de l'Aid Worker Security Database (AWSD), distribuées par Humanitarian Data Exchange (HDX).

La réalisation suit une approche progressive, avec validation technique de chaque phase avant de poursuivre.

## 2. État d'avancement

| Phase | Intitulé | Statut |
|---|---|---|
| 01 | Fondation technique et documentation | En cours |
| 02 | Découverte et audit initial des données | À venir |
| 03 | Architecture d'ingestion HDX | À venir |
| 04 | Pipeline Bronze | À venir |
| 05 | Qualité et transformations Silver | À venir |
| 06 | Modélisation et stockage MySQL | À venir |
| 07 | Modélisation analytique Gold | À venir |
| 08 | Analytics et Business Intelligence | À venir |
| 09 | Automatisation et orchestration | À venir |
| 10 | Tests avancés et déploiement | À venir |

---

## 3. Phase 01 - Fondation technique

**Objectif :** établir un environnement de développement reproductible et une structure de dépôt professionnelle.

### Travaux prévus

- [x] Création de l'arborescence initiale.
- [x] Configuration de Python 3.13.
- [x] Création de l'environnement virtuel.
- [x] Installation des dépendances.
- [x] Résolution du problème de chargement des extensions SQLAlchemy.
- [x] Création du README initial.
- [x] Documentation de l'architecture technique.
- [ ] Documentation complète de la feuille de route.
- [ ] Documentation de la gouvernance des données.
- [ ] Documentation de la stratégie de qualité.
- [ ] Vérification de l'ensemble des fichiers.
- [ ] Configuration du workflow CI.
- [ ] Initialisation du dépôt GitHub distant.
- [ ] Premier commit officiel.

### Critères d'acceptation

- Environnement Python fonctionnel.
- Dépendances vérifiées.
- Documentation initiale cohérente.
- Arborescence validée.
- Dépôt Git initialisé et versionné.

**Livrable :** fondation technique AHII prête pour l'audit des données.

---

## 4. Phase 02 - Découverte et audit initial HDX/AWSD

**Objectif :** comprendre précisément la structure, la couverture et la qualité de la ressource Global Security Incidents.

### Travaux prévus

#### 4.1 Découverte des sources

- Examiner les métadonnées du dataset HDX.
- Vérifier l'API Datastore principale.
- Vérifier l'API Datastore localisée en espagnol.
- Vérifier l'URL de téléchargement CSV.
- Identifier les dates de publication et de modification.
- Vérifier les informations de provenance.

#### 4.2 Téléchargement contrôlé

- Télécharger le fichier CSV.
- Vérifier le code HTTP.
- Vérifier le type de contenu.
- Vérifier la taille du fichier.
- Calculer le checksum SHA-256.
- Enregistrer les métadonnées d'ingestion.

#### 4.3 Profilage des données

- Déterminer le nombre de lignes.
- Déterminer le nombre de colonnes.
- Identifier les noms des variables.
- Identifier les types de données.
- Examiner les premières et dernières observations.
- Mesurer les valeurs manquantes.
- Identifier les doublons.
- Examiner les distributions statistiques.

#### 4.4 Analyse de qualité

- Vérifier la cohérence des dates.
- Examiner les catégories disponibles.
- Examiner les informations géographiques.
- Identifier les anomalies.
- Documenter les limites de couverture.
- Distinguer les données absentes des données non applicables.

#### 4.5 Documentation

- Créer le dictionnaire de données.
- Produire un rapport de profilage.
- Documenter les règles de qualité.
- Identifier les transformations nécessaires.
- Préparer les spécifications du modèle de données.

### Livrables

- Fichier source CSV local.
- Rapport d'audit initial.
- Dictionnaire de données.
- Rapport de qualité.
- Inventaire des variables.
- Spécification initiale du modèle de données.

### Critères d'acceptation

- Source identifiée et vérifiée.
- Fichier téléchargé et intègre.
- Schéma documenté.
- Profilage reproductible.
- Anomalies documentées.
- Modèle de données suffisamment spécifié pour passer à la phase suivante.

---

## 5. Phase 03 - Architecture d'ingestion HDX

**Objectif :** développer un composant Python réutilisable pour communiquer avec les API HDX.

### Travaux prévus

- Développer le client HTTP HDX.
- Centraliser les endpoints.
- Gérer les paramètres de requête.
- Implémenter les délais d'attente.
- Gérer les erreurs HTTP.
- Ajouter les mécanismes de retry.
- Implémenter la pagination Datastore.
- Contrôler les réponses JSON.
- Récupérer les métadonnées des ressources.
- Tester les endpoints disponibles.

### Livrables

- `hdx_client.py`
- `download.py`
- Tests unitaires.
- Documentation des endpoints.
- Gestion des erreurs réseau.

### Critères d'acceptation

- Connexion HDX fonctionnelle.
- Extraction contrôlée.
- Gestion des erreurs opérationnelle.
- Tests automatisés réussis.

---

## 6. Phase 04 - Pipeline Bronze

**Objectif :** mettre en place la conservation des données sources et la traçabilité des ingestions.

### Travaux prévus

- Définir la stratégie de stockage.
- Implémenter le téléchargement automatisé.
- Conserver les fichiers originaux.
- Calculer les checksums.
- Enregistrer les métadonnées.
- Détecter les changements de ressources.
- Gérer les nouvelles versions du dataset.

### Livrables

- Pipeline d'ingestion Bronze.
- Métadonnées d'exécution.
- Historique des téléchargements.
- Journalisation des opérations.

### Critères d'acceptation

- Données sources conservées.
- Intégrité vérifiable.
- Provenance documentée.
- Ingestion reproductible.

---

## 7. Phase 05 - Qualité et transformations Silver

**Objectif :** produire des données propres, cohérentes et standardisées.

### Travaux prévus

- Normaliser les noms des colonnes.
- Convertir les types de données.
- Standardiser les dates.
- Gérer les valeurs manquantes.
- Identifier les doublons.
- Appliquer les règles de validation.
- Documenter les corrections.
- Construire les tests de qualité.

### Livrables

- Pipeline de transformation.
- Données Silver.
- Règles de validation.
- Rapport de qualité.
- Tests automatisés.

### Critères d'acceptation

- Transformations reproductibles.
- Règles de qualité exécutables.
- Anomalies identifiées et documentées.
- Données Silver validées.

---

## 8. Phase 06 - Modélisation et stockage MySQL

**Objectif :** construire une architecture relationnelle adaptée aux données AWSD.

### Travaux prévus

- Concevoir le MCD.
- Concevoir le MLD.
- Concevoir le MPD.
- Définir les clés primaires.
- Définir les clés étrangères.
- Définir les contraintes d'intégrité.
- Déterminer les index.
- Créer les scripts DDL.
- Développer les composants SQLAlchemy.
- Implémenter le chargement des données.

### Livrables

- Documentation de modélisation.
- Scripts SQL.
- Modèles SQLAlchemy.
- Base de données AHII.
- Pipeline de chargement.

### Critères d'acceptation

- Modèle relationnel validé.
- Intégrité référentielle assurée.
- Chargement fonctionnel.
- Tests d'intégration réussis.

---

## 9. Phase 07 — Modélisation analytique Gold

**Objectif :** préparer les données pour les analyses statistiques et décisionnelles.

### Travaux prévus

- Identifier les dimensions analytiques.
- Définir les tables de faits.
- Construire les dimensions temporelles.
- Construire les dimensions géographiques.
- Définir les mesures.
- Développer les agrégations.
- Optimiser les requêtes analytiques.

### Livrables

- Modèle analytique.
- Tables Gold.
- Documentation des indicateurs.
- Requêtes SQL analytiques.

### Critères d'acceptation

- Modèle analytique documenté.
- Indicateurs reproductibles.
- Résultats cohérents avec les données sources.

---

## 10. Phase 08 — Analytics et Business Intelligence

**Objectif :** transformer les données préparées en informations analytiques exploitables.

### Axes d'analyse envisagés

- Évolution temporelle des incidents.
- Répartition géographique.
- Distribution par catégories d'incidents.
- Évolution des indicateurs par période.
- Comparaisons entre zones géographiques.
- Analyse descriptive des variables disponibles.

### Technologies envisagées

- Python.
- SQL.
- Pandas.
- Power BI.
- Éventuellement Metabase.

### Livrables

- Bibliothèque d'indicateurs.
- Modèle analytique documenté.
- Dashboard interactif.
- Rapport d'analyse.

### Critères d'acceptation

- Indicateurs vérifiables.
- Visualisations cohérentes.
- Sources et limites documentées.

---

## 11. Phase 09 — Automatisation et orchestration

**Objectif :** automatiser l'exécution des pipelines.

### Travaux prévus

- Définir les dépendances entre tâches.
- Construire les workflows.
- Configurer les exécutions planifiées.
- Ajouter la gestion des échecs.
- Mettre en place les mécanismes de reprise.
- Suivre les exécutions.
- Mesurer les performances.

### Technologies envisagées

- Prefect ou Apache Airflow.
- Docker.
- GitHub Actions.

### Livrables

- Workflows automatisés.
- Configuration d'orchestration.
- Logs d'exécution.
- Documentation opérationnelle.

---

## 12. Phase 10 — Tests avancés et déploiement

**Objectif :** préparer une version stable, documentée et reproductible.

### Travaux prévus

- Renforcer les tests unitaires.
- Développer les tests d'intégration.
- Développer les tests end-to-end.
- Configurer la CI.
- Conteneuriser les composants.
- Documenter les procédures de déploiement.
- Préparer les sauvegardes.
- Documenter les procédures de reprise.

### Livrables

- Suite de tests complète.
- Pipeline CI.
- Images Docker.
- Documentation de déploiement.
- Version stable du projet.

---

## 13. Gestion des versions

Les versions seront organisées selon une approche progressive :

| Version | Objectif |
|---|---|
| 0.1.0 | Fondation technique |
| 0.2.0 | Audit et découverte des données |
| 0.3.0 | Ingestion HDX |
| 0.4.0 | Bronze et Silver |
| 0.5.0 | Architecture MySQL |
| 0.6.0 | Modélisation Gold |
| 0.7.0 | Analytics et BI |
| 0.8.0 | Automatisation |
| 1.0.0 | Première version complète |

Les numéros de version représentent des objectifs de livraison, pas des fonctionnalités déjà disponibles.

## 14. Principes de pilotage

Le développement suit les règles suivantes :

1. Une phase doit être validée avant de considérer la suivante comme terminée.
2. Chaque livrable doit être documenté.
3. Les données ne doivent pas être modifiées sans traçabilité.
4. Les transformations doivent être testables et reproductibles.
5. Les décisions architecturales doivent être justifiées.
6. Les résultats analytiques doivent être vérifiables.
7. Les secrets et données sensibles ne doivent pas être publiés.

## 15. État actuel du projet

Le projet dispose d'une première fondation locale sous Windows, avec Python 3.13 et un environnement virtuel fonctionnel.

Les prochaines priorités sont :

- Terminer la documentation initiale.
- Valider l'arborescence.
- Finaliser le dépôt Git.
- Préparer l'audit de la ressource Global Security Incidents.

Le téléchargement du dataset et son audit détaillé constituent le début de la Phase 02.

---

**AWSD Humanitarian Incident Intelligence**  
**FullStackFlow-dev - Data Engineering Project**