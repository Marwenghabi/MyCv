# Implementation Plan: cv-optimization

## Overview

Optimisation du CV en ligne de Marwen Ghabi (HTML/CSS/JS vanilla, single-page). Les modifications portent sur deux fichiers : `index.html` (corrections orthographiques, refonte de l'accroche, enrichissement STAR, compatibilité ATS) et `index.js` (mise à jour i18n et fix fallback clé absente). Aucune nouvelle dépendance n'est introduite.

## Tasks

- [-] 1. Corrections orthographiques et lexicales dans `index.html`
  - Corriger le lien du Nav_Menu : "Objetcifs" → "Objectifs Professionnels"
  - Corriger les deux entrées Education_Section : "Institue supérieure..." → "Institut Supérieur de l'informatique et de gestion de Kairouan"
  - Corriger l'entrée lycée : "Lycée djeune fille kairouan" → "Lycée de jeunes filles Kairouan"
  - Corriger la date Profindis : "Fevier 2020 -Juillet 2020" → "Février 2020 - Juillet 2020"
  - Corriger la date Media Web Services (fin d'études) : "Fevier 2017 - Avril 2017" → "Février 2017 - Avril 2017"
  - Corriger la date LATIS : "Mars 2019 - Fevier 2020" → "Mars 2019 - Février 2020"
  - Corriger description Profindis : "blokchain" → "Blockchain"
  - Corriger description LATIS : "Teste les nœuds communique" → "Test des nœuds communiquant"
  - _Requirements: 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8_

- [ ] 2. Refonte de l'accroche profil (About_Section) dans `index.html` et `index.js`
  - [-] 2.1 Remplacer le texte du paragraphe `<p data-i18n-key="descriptioninfo">` par la nouvelle accroche professionnelle FR dans `index.html`
    - Conserver l'attribut `data-i18n-key="descriptioninfo"` sur le paragraphe
    - Nouvelle accroche FR : "Développeur Full Stack & DevOps avec plus de 3 ans d'expérience dans la conception et le déploiement de solutions logicielles robustes. Spécialisé en Java/Spring Boot, React.js et architectures microservices, j'interviens sur l'ensemble du cycle de vie logiciel — de l'analyse fonctionnelle au déploiement CI/CD. Rigoureux, orienté qualité et passionné par les technologies Cloud et DevOps (Azure, Docker, SonarQube)."
    - _Requirements: 2.1, 2.4_

  - [~] 2.2 Mettre à jour les clés `descriptioninfo` et `experience` dans `index.js`
    - Clé `"fr"` → `descriptioninfo` : nouvelle accroche FR
    - Clé `"en"` → `descriptioninfo` : nouvelle accroche EN ("Full Stack & DevOps Developer with 3+ years of experience designing and deploying robust software solutions. Specialized in Java/Spring Boot, React.js and microservices architectures, I cover the full software lifecycle — from functional analysis to CI/CD deployment. Detail-oriented, quality-driven and passionate about Cloud and DevOps technologies (Azure, Docker, SonarQube).")
    - Clé `"fr"` → `experience` : "Expérience"
    - Clé `"en"` → `experience` : "Work Experience"
    - _Requirements: 2.2, 2.3, 5.1, 5.2_

  - [~] 2.3 Corriger la fonction `translateElement` dans `index.js` pour le fallback sur clé absente
    - Remplacer l'accès direct `translations[locale][key]` par un accès sécurisé avec test `if (translation !== undefined)`
    - Si la clé est absente, ne pas modifier `element.innerText` et ne lever aucune erreur
    - _Requirements: 5.3, 5.4, 5.5_

  - [ ]* 2.4 Écrire le test de propriété Property 1 — Injection i18n conforme à la locale active
    - **Property 1 : Pour toute clé présente dans `translations[locale]`, `translateElement` doit injecter exactement `translations[locale][key]` dans `element.innerText`**
    - **Validates: Requirements 2.2, 2.3, 5.3, 5.4**
    - Utiliser fast-check avec `fc.constantFrom('fr', 'en')` et `fc.constantFrom(...Object.keys(translations['fr']))`
    - `numRuns: 100`

  - [ ]* 2.5 Écrire le test de propriété Property 2 — Fallback sans erreur et sans écrasement sur clé absente
    - **Property 2 : Pour toute clé absente du dictionnaire, `translateElement` ne doit ni lever d'exception ni modifier `element.innerText`**
    - **Validates: Requirements 5.5**
    - Utiliser fast-check avec `fc.string().filter(k => !(k in translations['fr']) && !(k in translations['en']))`
    - `numRuns: 100`

- [~] 3. Checkpoint — Vérifier l'i18n
  - Ensure all tests pass, ask the user if questions arise.

- [ ] 4. Enrichissement des descriptions d'expériences (méthode STAR) dans `index.html`
  - [~] 4.1 Restructurer le bloc Vortex Technologies en sous-sections thématiques
    - Remplacer le contenu du `<p>` de description par quatre axes : `<strong>Analyse & Architecture :</strong>`, `<strong>Développement Full Stack :</strong>`, `<strong>Qualité & Sécurité :</strong>`, `<strong>DevOps & CI/CD :</strong>` selon le contenu du rapport d'audit
    - Conserver dates, titre de poste et nom d'entreprise existants
    - _Requirements: 3.1, 3.3_

  - [~] 4.2 Restructurer le bloc IGA Tunisie en sous-sections thématiques
    - Remplacer le contenu du `<p>` de description par trois axes : `<strong>Secteur Assurance :</strong>`, `<strong>Refactoring & Performance :</strong>`, `<strong>Stack Technique :</strong>` selon le contenu du rapport d'audit
    - Conserver dates, titre de poste et nom d'entreprise existants
    - _Requirements: 3.2, 3.3_

- [ ] 5. Compatibilité ATS — Skills_Section dans `index.html`
  - [~] 5.1 Ajouter les attributs `aria-label` sur chaque icône `<i>` de la liste `.list-inline.dev-icons`
    - Chaque `<i>` doit recevoir un `aria-label` non vide correspondant au nom de la technologie : Java, Spring, PHP, Python, Node.js, HTML5, CSS3, React, JavaScript, Angular, Sass, MongoDB, MySQL, SQL Server, Azure, Docker, Grunt, npm, Git, GitHub, GitLab
    - _Requirements: 4.1_

  - [~] 5.2 Ajouter la liste textuelle des compétences techniques après la liste d'icônes
    - Insérer `<ul class="list-inline list-skills-text mt-3" aria-label="Liste des compétences techniques">` avec 17 technologies minimum sous forme de `<li class="list-inline-item badge badge-secondary m-1">`
    - Technologies à inclure : Java, Spring Boot, React.js, Angular, Node.js, HTML5, CSS3, JavaScript, PHP, Python, MongoDB, MySQL, SQL Server, Docker, Azure DevOps, Git, SonarQube
    - _Requirements: 4.2, 4.3_

  - [ ]* 5.3 Écrire le test de propriété Property 3 — Présence de `aria-label` sur toutes les icônes de compétences
    - **Property 3 : Pour tout `<i>` enfant d'un `<li>` dans `.list-inline.dev-icons`, l'attribut `aria-label` doit être présent et non vide**
    - **Validates: Requirements 4.1**
    - Utiliser fast-check avec `fc.integer({ min: 0, max: icons.length - 1 })`
    - `numRuns: icons.length`

- [~] 6. Checkpoint final — Vérifier l'ensemble des modifications
  - Ensure all tests pass, ask the user if questions arise.

## Notes

- Les tâches marquées avec `*` sont optionnelles et peuvent être passées pour un MVP plus rapide
- Les tests de propriétés (fast-check) nécessitent un environnement Node.js avec Jest ou Vitest
- Chaque tâche référence les critères d'acceptance correspondants pour la traçabilité
- Les checkpoints permettent une validation incrémentale
- Le texte statique dans `index.html` est en français (locale par défaut) ; l'i18n_System écrase ce contenu si la locale active est `"en"`
- Aucune modification CSS n'est requise ; les badges `badge-secondary` Bootstrap 4 sont déjà disponibles

## Task Dependency Graph

```json
{
  "waves": [
    { "id": 0, "tasks": ["1", "2.1"] },
    { "id": 1, "tasks": ["2.2", "2.3"] },
    { "id": 2, "tasks": ["2.4", "2.5", "4.1"] },
    { "id": 3, "tasks": ["4.2", "5.1"] },
    { "id": 4, "tasks": ["5.2"] },
    { "id": 5, "tasks": ["5.3"] }
  ]
}
```
