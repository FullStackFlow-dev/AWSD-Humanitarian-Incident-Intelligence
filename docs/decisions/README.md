# Registre des décisions techniques

## 1. Objectif

Ce répertoire conserve les décisions architecturales et techniques importantes prises pendant le développement du projet **AWSD Humanitarian Incident Intelligence (AHII)**.

Il permet de comprendre les choix réalisés, leurs motivations et leurs conséquences.

## 2. Principes

Chaque décision importante doit :

- Être documentée.
- Présenter le contexte.
- Décrire les options envisagées.
- Expliquer le choix retenu.
- Présenter les conséquences.
- Être révisable si les contraintes évoluent.

## 3. Convention de nommage

Format recommandé :

```text
ADR-{numero}-{titre-court}.md
```

Exemples :

```text
ADR-001-python-version.md
ADR-002-database-selection.md
ADR-003-data-architecture.md
```

ADR signifie Architecture Decision Record.

## 4. Modèle ADR

Chaque nouvelle décision devra utiliser le modèle suivant :

```markdown
# ADR-XXX — Titre de la décision

- Statut : Proposé | Accepté | Remplacé | Rejeté
- Date : YYYY-MM-DD
- Responsable : Équipe projet

## 1. Contexte

Présenter le problème et les contraintes.

## 2. Options envisagées

Présenter les solutions possibles.

## 3. Décision

Décrire le choix retenu.

## 4. Justification

Expliquer les raisons du choix.

## 5. Conséquences

Décrire les avantages, les limites et les impacts.

## 6. Références

Ajouter les ressources techniques utiles.
```

## 5. Décisions initiales du projet

Les décisions suivantes sont retenues comme base de travail :

| Référence | Sujet | Décision |
|---|---|---|
| ADR-001 | Version Python | Python 3.13 |
| ADR-002 | Base de données principale | MySQL 8.4 LTS |
| ADR-003 | Architecture des données | Bronze / Silver / Gold |
| ADR-004 | Langage principal | Python |
| ADR-005 | Outil analytique cible | Power BI |

Ces décisions pourront être détaillées dans des fichiers ADR individuels si leur justification nécessite une documentation approfondie.

## 6. Gestion des changements

Une décision remplacée ne doit pas être supprimée.

Son statut doit être actualisé et une référence vers la décision qui la remplace doit être ajoutée.

## 7. Gouvernance

Le registre doit évoluer avec le projet.

Les décisions concernant la modélisation des données, les technologies, l'infrastructure, les performances, la sécurité et le déploiement doivent être documentées lorsqu'elles ont un impact significatif.