# Design Document — cv-optimization

## Overview

Cette feature optimise le CV en ligne de Marwen Ghabi (single-page HTML/CSS/JS vanilla, hébergé sur GitHub Pages) sur la base d'un rapport d'audit professionnel. Les modifications portent sur deux fichiers : `index.html` (contenu et structure DOM) et `index.js` (système i18n FR/EN).

Les cinq axes d'amélioration sont :
1. Corrections orthographiques et lexicales (8 corrections ciblées dans `index.html`)
2. Refonte de l'accroche profil (About_Section, bilingue via i18n_System)
3. Enrichissement des descriptions d'expériences en sous-sections thématiques (méthode STAR)
4. Compatibilité ATS : `aria-label` sur les icônes + liste textuelle des compétences
5. Mise à jour des clés `descriptioninfo` et `experience` dans `index.js` avec fallback sur clé absente

Aucune dépendance externe nouvelle n'est introduite. Le stack reste Bootstrap 4, FontAwesome 5, Devicons et jQuery (scroll uniquement, non modifié).

---

## Architecture

Le CV est une single-page application statique sans build step obligatoire (hormis le watch SCSS/Gulp optionnel). L'architecture est plate :

```
index.html   ← structure HTML, contenu statique FR, icônes
index.js     ← i18n_System : dictionnaire FR/EN + injection DOM au chargement
css/         ← styles compilés (non modifiés dans cette feature)
```

Le flux d'exécution au chargement de la page :

```mermaid
sequenceDiagram
    participant Browser
    participant index.html
    participant index.js

    Browser->>index.html: GET /
    index.html-->>Browser: DOM initial (texte FR statique)
    Browser->>index.js: exécution script
    index.js->>localStorage: getItem('locale')
    localStorage-->>index.js: "fr" | "en" | null → fallback "fr"
    index.js->>Browser: querySelectorAll("[data-i18n-key]")
    loop Pour chaque élément i18n
        index.js->>Browser: element.innerText = translations[locale][key]
    end
    index.js->>Browser: mise à jour libellé bouton langue
```

**Décision d'architecture :** Le texte statique dans `index.html` est en français (locale par défaut). L'i18n_System écrase ce contenu si la locale active est différente. Le fallback en cas de clé absente consiste à ne **pas** modifier le `innerText` de l'élément, ce qui préserve le contenu HTML statique.

---

## Components and Interfaces

### 1. `index.html` — Sections modifiées

| Section | Élément ciblé | Nature de la modification |
|---|---|---|
| Nav_Menu | `<a href="#about">` | Texte : "Objetcifs" → "Objectifs Professionnels" |
| About_Section | `<p data-i18n-key="descriptioninfo">` | Remplacement du texte d'accroche |
| Experience_Section | Blocs Vortex Technologies et IGA Tunisie | Restructuration en sous-sections thématiques |
| Experience_Section | Dates des stages Profindis, LATIS, Media Web Services | Corrections orthographiques des mois |
| Experience_Section | Description Profindis | "blokchain" → "Blockchain" |
| Experience_Section | Description LATIS | "Teste les nœuds communique" → "Test des nœuds communiquant" |
| Education_Section | Deux entrées "Institue supérieure..." | "Institut Supérieur de l'informatique et de gestion de Kairouan" |
| Education_Section | Entrée lycée | "Lycée djeune fille kairouan" → "Lycée de jeunes filles Kairouan" |
| Skills_Section | `<li>` dev-icons | Ajout `aria-label` sur chaque `<i>` |
| Skills_Section | Après la liste d'icônes | Ajout `<ul class="list-skills-text">` avec noms textuels |

### 2. `index.js` — i18n_System modifié

**Interface du dictionnaire de traductions :**

```javascript
const translations = {
  "fr": {
    "descriptioninfo": "...",  // nouvelle accroche FR
    "experience": "Expérience"
  },
  "en": {
    "descriptioninfo": "...",  // nouvelle accroche EN
    "experience": "Work Experience"
  }
};
```

**Interface de `translateElement` (comportement modifié) :**

```javascript
function translateElement(element) {
  const key = element.getAttribute("data-i18n-key");
  const translation = translations[locale]?.[key];
  // Fallback : si la clé est absente, ne pas modifier l'innerText
  if (translation !== undefined) {
    element.innerText = translation;
  }
  // Aucune erreur levée si clé absente
}
```

> **Décision :** L'utilisation de l'optional chaining (`?.`) ou d'un test `if (translation !== undefined)` est préférable au simple accès direct qui retournerait `undefined` et écraserait le contenu avec la chaîne `"undefined"`.

---

## Data Models

### Structure d'une entrée d'expérience enrichie (Vortex Technologies)

```html
<div class="resume-item d-flex flex-column flex-md-row mb-5">
  <div class="resume-content mr-auto">
    <h3 class="mb-0">Développeur Full Stack &amp; DevOps</h3>
    <div class="subheading mb-4" style="color: #bd5d38;">Société Vortex Technologies</div>
    <div class="subheading mb-3">Description</div>
    <p>
      <strong>Analyse &amp; Architecture :</strong> ...<br>
      <strong>Développement Full Stack :</strong> ...<br>
      <strong>Qualité &amp; Sécurité :</strong> ...<br>
      <strong>DevOps &amp; CI/CD :</strong> ...
    </p>
  </div>
  <div class="resume-date text-md-right">
    <span class="text-primary">Juin 2022 - Aujourd'hui</span>
  </div>
</div>
```

### Structure d'une icône avec aria-label (Skills_Section)

```html
<!-- Avant -->
<li class="list-inline-item"><i class="fab fa-java"></i></li>

<!-- Après -->
<li class="list-inline-item"><i class="fab fa-java" aria-label="Java"></i></li>
```

### Structure de la liste textuelle de compétences

```html
<ul class="list-inline list-skills-text mt-3" aria-label="Liste des compétences techniques">
  <li class="list-inline-item badge badge-secondary m-1">Java</li>
  <li class="list-inline-item badge badge-secondary m-1">Spring Boot</li>
  <!-- ... 17 technologies minimum -->
</ul>
```

> **Décision :** L'utilisation de `<ul>` avec badges Bootstrap est cohérente avec le style existant, lisible par les ATS (texte brut), et visuellement intégrée sans CSS custom supplémentaire.

### Dictionnaire i18n — nouvelles valeurs

**Clé `descriptioninfo` — FR :**
```
Développeur Full Stack & DevOps avec plus de 3 ans d'expérience dans la conception et le
déploiement de solutions logicielles robustes. Spécialisé en Java/Spring Boot, React.js et
architectures microservices, j'interviens sur l'ensemble du cycle de vie logiciel — de
l'analyse fonctionnelle au déploiement CI/CD. Rigoureux, orienté qualité et passionné par
les technologies Cloud et DevOps (Azure, Docker, SonarQube).
```

**Clé `descriptioninfo` — EN :**
```
Full Stack & DevOps Developer with 3+ years of experience designing and deploying robust
software solutions. Specialized in Java/Spring Boot, React.js and microservices architectures,
I cover the full software lifecycle — from functional analysis to CI/CD deployment. Detail-
oriented, quality-driven and passionate about Cloud and DevOps technologies (Azure, Docker,
SonarQube).
```

---

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system — essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### Property 1: Injection i18n conforme à la locale active

*Pour toute* clé présente dans le dictionnaire `translations[locale]` et pour tout élément DOM portant l'attribut `data-i18n-key` égal à cette clé, après exécution de `translateElement`, l'`innerText` de l'élément doit être strictement égal à `translations[locale][key]`.

**Validates: Requirements 2.2, 2.3, 5.3, 5.4**

---

### Property 2: Fallback sans erreur et sans écrasement sur clé absente

*Pour toute* clé absente du dictionnaire `translations[locale]` (c'est-à-dire `translations[locale][key] === undefined`), l'exécution de `translateElement` ne doit ni lever d'exception JavaScript, ni modifier l'`innerText` de l'élément cible.

**Validates: Requirements 5.5**

---

### Property 3: Présence de aria-label sur toutes les icônes de compétences

*Pour tout* élément `<i>` enfant d'un `<li>` dans la liste `.list-inline.dev-icons`, l'attribut `aria-label` doit être présent et sa valeur doit être une chaîne non vide.

**Validates: Requirements 4.1**

---

## Error Handling

### i18n_System — clé de traduction absente

**Comportement actuel (bug) :** `element.innerText = translations[locale][key]` écrase le contenu avec `"undefined"` si la clé n'existe pas.

**Comportement attendu après fix :**

```javascript
function translateElement(element) {
  const key = element.getAttribute("data-i18n-key");
  const translation = translations[locale] && translations[locale][key];
  if (translation !== undefined && translation !== null) {
    element.innerText = translation;
  }
  // Silencieux si clé absente — le texte HTML statique est conservé
}
```

**Cas couverts :**
- Clé présente dans la locale active → injection normale
- Clé absente dans la locale active → texte statique conservé, aucune erreur
- Locale inconnue (ni "fr" ni "en") → fallback `FALLBACK_LOCAL = "fr"` déjà géré en tête de `index.js`

### Compatibilité navigateur

Les modifications n'introduisent aucune API non standard. `aria-label`, `badge` Bootstrap et `optional chaining` (`?.`) sont supportés par Chrome 80+, Firefox 74+, Edge 80+. Si la cible est des navigateurs anciens (IE11), remplacer `?.` par un test `&&` explicite (déjà proposé ci-dessus).

---

## Testing Strategy

### Évaluation de l'applicabilité du PBT

Cette feature porte sur :
- Des corrections textuelles statiques dans un fichier HTML (EXAMPLE tests)
- Un mécanisme i18n de type lookup de dictionnaire avec injection DOM (logique testable en PBT pour le comportement universel)
- L'ajout d'attributs HTML (`aria-label`) sur un ensemble fini d'éléments (PROPERTY)

**PBT applicable** pour les Properties 1, 2 et 3 car :
- La logique `translateElement` est une fonction pure sur (locale, clé, élément) → résultat déterministe et testable sur tout le domaine
- La vérification `aria-label` sur chaque icône est une propriété universelle sur un ensemble d'éléments DOM

**PBT non applicable** pour les corrections textuelles statiques (Requirements 1, 3) : ce sont des valeurs fixes vérifiées par des tests d'exemple.

**Librairie PBT recommandée :** [fast-check](https://github.com/dubzzz/fast-check) (JavaScript, sans dépendance framework, compatible avec Jest/Vitest).

---

### Tests unitaires (example-based)

Ces tests vérifient les corrections textuelles fixes et la structure DOM après modification.

| Test | Critère validé |
|---|---|
| Nav_Menu contient "Objectifs Professionnels" | 1.1 |
| Education_Section — 2 entrées ISIGK corrigées | 1.2 |
| Education_Section — lycée corrigé | 1.3 |
| Profindis date "Février 2020 - Juillet 2020" | 1.4 |
| Media Web Services date "Février 2017 - Avril 2017" | 1.5 |
| LATIS date "Mars 2019 - Février 2020" | 1.6 |
| Profindis description contient "Blockchain" | 1.7 |
| LATIS description contient "Test des nœuds communiquant" | 1.8 |
| About_Section p[data-i18n-key="descriptioninfo"] existe | 2.4 |
| Vortex — 4 sous-sections présentes | 3.1 |
| IGA — 3 sous-sections présentes | 3.2 |
| Dates/titres entrées non modifiées inchangés | 3.3 |
| Skills_Section contient liste textuelle avec 17 technologies | 4.2 |
| translations["fr"]["descriptioninfo"] non vide | 5.1 |
| translations["en"]["descriptioninfo"] non vide | 5.2 |

### Tests de propriétés (property-based, fast-check)

**Configuration :** minimum 100 itérations par propriété (paramètre `numRuns: 100` dans fast-check).

#### Property 1 — Injection i18n conforme à la locale active

```javascript
// Feature: cv-optimization, Property 1: Injection i18n conforme à la locale active
it('injecte la bonne traduction pour toute clé présente', () => {
  fc.assert(fc.property(
    fc.constantFrom('fr', 'en'),          // locale arbitraire
    fc.constantFrom(...Object.keys(translations['fr'])),  // clé arbitraire
    (locale, key) => {
      const element = document.createElement('p');
      element.setAttribute('data-i18n-key', key);
      element.innerText = 'texte initial';
      translateElement(element, locale, translations);
      return element.innerText === translations[locale][key];
    }
  ), { numRuns: 100 });
});
```

#### Property 2 — Fallback sans erreur sur clé absente

```javascript
// Feature: cv-optimization, Property 2: Fallback sans erreur et sans écrasement sur clé absente
it('ne modifie pas l\'élément si la clé est absente', () => {
  fc.assert(fc.property(
    fc.constantFrom('fr', 'en'),
    fc.string().filter(k => !(k in translations['fr']) && !(k in translations['en'])),
    (locale, absentKey) => {
      const element = document.createElement('p');
      element.setAttribute('data-i18n-key', absentKey);
      const originalText = 'texte conservé';
      element.innerText = originalText;
      expect(() => translateElement(element, locale, translations)).not.toThrow();
      return element.innerText === originalText;
    }
  ), { numRuns: 100 });
});
```

#### Property 3 — aria-label sur toutes les icônes de compétences

```javascript
// Feature: cv-optimization, Property 3: Présence de aria-label sur toutes les icônes de compétences
it('chaque icône dans dev-icons a un aria-label non vide', () => {
  const icons = document.querySelectorAll('.list-inline.dev-icons li i');
  fc.assert(fc.property(
    fc.integer({ min: 0, max: icons.length - 1 }),
    (index) => {
      const ariaLabel = icons[index].getAttribute('aria-label');
      return ariaLabel !== null && ariaLabel.trim().length > 0;
    }
  ), { numRuns: icons.length });
});
```

### Tests de smoke

- Rendu visuel manuel dans Chrome, Firefox et Edge après déploiement (Requirement 4.3)
- Vérification que le bouton de changement de langue fonctionne en FR↔EN après les modifications
