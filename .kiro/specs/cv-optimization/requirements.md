# Requirements Document

## Introduction

Cette feature vise à optimiser le CV en ligne (portfolio HTML/CSS/JS) de Marwen Ghabi sur la base d'un rapport d'audit professionnel. Les améliorations portent sur cinq axes : corrections orthographiques et lexicales, refonte de l'accroche profil, enrichissement des descriptions d'expériences (méthode STAR), compatibilité ATS (Applicant Tracking System), et mise à jour des traductions FR/EN dans le système i18n.

Les fichiers concernés sont `index.html` (contenu HTML du CV) et `index.js` (système de traduction FR/EN).

## Glossary

- **CV_Page** : La page HTML unique constituant le CV en ligne (`index.html`).
- **Nav_Menu** : La barre de navigation latérale fixe listant les sections du CV.
- **About_Section** : La section « À propos » (`#about`) contenant l'accroche professionnelle et les coordonnées.
- **Experience_Section** : La section expériences professionnelles (`#experience`).
- **Education_Section** : La section formation (`#education`).
- **Skills_Section** : La section compétences (`#skills`).
- **i18n_System** : Le système de traduction FR/EN géré dans `index.js`.
- **ATS** : Applicant Tracking System — logiciel de recrutement qui analyse automatiquement les CV.
- **STAR** : Méthode de rédaction Situation-Tâche-Action-Résultat pour décrire des expériences professionnelles.

---

## Requirements

### Requirement 1: Corrections orthographiques et lexicales

**User Story:** En tant que recruteur ou visiteur du CV, je veux lire un contenu sans fautes d'orthographe ni erreurs lexicales, afin d'avoir une impression professionnelle et crédible du candidat.

#### Acceptance Criteria

1. THE CV_Page SHALL afficher « Objectifs Professionnels » dans le Nav_Menu à la place de « Objetcifs ».
2. THE Education_Section SHALL afficher « Institut Supérieur de l'informatique et de gestion de Kairouan » à la place de « Institue supérieure de l'informatique et de gestion de Kairouan » (correction présente pour les deux entrées concernées).
3. THE Education_Section SHALL afficher « Lycée de jeunes filles Kairouan » à la place de « Lycée djeune fille kairouan ».
4. THE Experience_Section SHALL afficher « Février 2020 - Juillet 2020 » à la place de « Fevier 2020 -Juillet 2020 » pour le stage Profindis.
5. THE Experience_Section SHALL afficher « Février 2017 - Avril 2017 » à la place de « Fevier 2017 - Avril 2017 » pour le stage Media Web Services (fin d'études).
6. THE Experience_Section SHALL afficher « Mars 2019 - Février 2020 » à la place de « Mars 2019 - Fevier 2020 » pour le stage LATIS.
7. THE Experience_Section SHALL afficher « Blockchain » à la place de « blokchain » dans la description du stage Profindis.
8. THE Experience_Section SHALL afficher « Test des nœuds communiquant » à la place de « Teste les nœuds communique » dans la description du stage LATIS.

---

### Requirement 2: Refonte de l'accroche profil (About_Section)

**User Story:** En tant que recruteur, je veux lire une accroche professionnelle orientée valeur dans la section « À propos », afin de comprendre rapidement le profil, les compétences clés et la valeur ajoutée du candidat.

#### Acceptance Criteria

1. THE About_Section SHALL afficher une accroche professionnelle remplaçant le texte générique actuel par le texte fourni dans le rapport d'audit (version FR).
2. WHEN la langue sélectionnée est « en », THE i18n_System SHALL afficher la version anglaise de la nouvelle accroche dans l'About_Section.
3. WHEN la langue sélectionnée est « fr », THE i18n_System SHALL afficher la version française de la nouvelle accroche dans l'About_Section.
4. THE About_Section SHALL conserver l'attribut `data-i18n-key="descriptioninfo"` sur le paragraphe de l'accroche pour assurer la compatibilité avec le i18n_System existant.

---

### Requirement 3: Enrichissement des descriptions d'expériences (méthode STAR)

**User Story:** En tant que recruteur, je veux lire des descriptions d'expériences professionnelles structurées et détaillées, afin d'évaluer précisément les responsabilités, les technologies maîtrisées et les apports du candidat.

#### Acceptance Criteria

1. THE Experience_Section SHALL afficher pour l'entrée « Vortex Technologies (Juin 2022 - Présent) » une description structurée couvrant les quatre axes suivants : Analyse & Architecture, Développement Full Stack, Qualité & Sécurité, DevOps & CI/CD, conformément au contenu fourni dans le rapport d'audit.
2. THE Experience_Section SHALL afficher pour l'entrée « IGA Tunisie (Mai 2021 - Juin 2022) » une description structurée couvrant les axes suivants : Secteur Assurance, Refactoring & Performance, Stack Technique, conformément au contenu fourni dans le rapport d'audit.
3. THE Experience_Section SHALL conserver les dates, titres de poste et noms d'entreprise existants pour toutes les autres entrées d'expérience non listées dans le rapport d'audit.

---

### Requirement 4: Compatibilité ATS (Applicant Tracking System)

**User Story:** En tant que candidat, je veux que mon CV soit correctement interprété par les logiciels ATS des recruteurs, afin de maximiser mes chances que mon dossier soit lu par un humain.

#### Acceptance Criteria

1. THE Skills_Section SHALL afficher, pour chaque icône de compétence de la liste `dev-icons`, un label textuel lisible (attribut `aria-label` ou texte visible alternatif) identifiant la technologie représentée.
2. THE Skills_Section SHALL afficher une liste textuelle des compétences techniques en complément des icônes graphiques existantes, listant au minimum les technologies suivantes : Java, Spring Boot, React.js, Angular, Node.js, HTML5, CSS3, JavaScript, PHP, Python, MongoDB, MySQL, SQL Server, Docker, Azure DevOps, Git, SonarQube.
3. THE CV_Page SHALL conserver la compatibilité avec les navigateurs modernes (Chrome, Firefox, Edge) après l'ajout de la liste textuelle de compétences.

---

### Requirement 5: Mise à jour des traductions i18n (index.js)

**User Story:** En tant qu'utilisateur du CV consultant la version anglaise, je veux lire un contenu anglais cohérent et professionnel reflétant les nouvelles descriptions, afin d'avoir la même qualité de présentation qu'en version française.

#### Acceptance Criteria

1. THE i18n_System SHALL contenir, dans le bloc de traduction `"fr"`, la version française de la nouvelle accroche professionnelle (clé `descriptioninfo`).
2. THE i18n_System SHALL contenir, dans le bloc de traduction `"en"`, la version anglaise de la nouvelle accroche professionnelle (clé `descriptioninfo`).
3. WHEN la page est chargée avec la locale `"fr"`, THE i18n_System SHALL injecter le texte français dans tous les éléments portant l'attribut `data-i18n-key`.
4. WHEN la page est chargée avec la locale `"en"`, THE i18n_System SHALL injecter le texte anglais dans tous les éléments portant l'attribut `data-i18n-key`.
5. IF une clé de traduction est absente pour la locale active, THEN THE i18n_System SHALL conserver le texte HTML existant de l'élément sans générer d'erreur JavaScript.
