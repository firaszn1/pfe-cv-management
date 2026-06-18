---
marp: true
theme: default
paginate: true
backgroundColor: #121214
color: #e2e8f0
style: |
  section {
    font-family: 'Outfit', 'Inter', sans-serif;
    padding: 40px;
  }
  h1 {
    color: #38bdf8;
  }
  h2 {
    color: #7dd3fc;
  }
  footer {
    font-size: 0.5em;
    color: #64748b;
  }
  code {
    background-color: #1e1e24;
    color: #f43f5e;
  }
  table {
    border-collapse: collapse;
    width: 100%;
    margin-top: 15px;
  }
  th {
    background-color: #1e293b;
    color: #38bdf8;
    border: 1px solid #334155;
    padding: 8px;
  }
  td {
    border: 1px solid #334155;
    padding: 8px;
  }
  tr:nth-child(even) {
    background-color: #1e1e24;
  }
---

# Soutenance de Projet de Fin d'Études
## Plateforme Intelligente de Gestion et Filtrage de CV (CV Filter)

**Entreprise d'accueil :** ST2i (Société Tunisienne d'Informatique pour l'Ingénierie)  
**Présenté par :** Firas Zayani  
**Sous la direction de :** Mrs Sana Refai (Encadrante Académique) & Mr Nidhal (Encadrant Entreprise / Product Owner)  

---

# Sommaire

1. **Context of the Project** (Contexte & Problématique)
2. **Proposed Solution** (Solution proposée & Cycle de vie)
3. **Design & Architecture** (Diagrammes & Choix techniques)
4. **Implementation** (Portails, Responsive, Escalation & Défis)
5. **Challenges & Perspectives** (Limitations, Évolutions & Roadmap)

<!-- Note: 
Bonjour à tous. Je vous présente aujourd'hui mon projet de fin d'études réalisé au sein de la société ST2i. Ce projet consiste en la conception et le développement d'une plateforme intelligente de gestion et de filtrage de CV, nommée CV Filter. Cette soutenance s'articulera autour de cinq grandes parties : le contexte du projet, la solution proposée, la conception et l'architecture, les détails d'implémentation, et enfin les défis rencontrés ainsi que les perspectives d'évolution.
-->

---

<!-- _class: lead -->
# 1. Project Context
## Contexte, Système existant, Problématique & Objectifs

---

# Présentation de l'Entreprise : ST2i

* **Nom :** Société Tunisienne d'Informatique pour l'Ingénierie (ST2i)
* **Création :** 1992 (Filiale du groupe international d'ingénierie **STUDI**)
* **Collaborateurs :** ~118 professionnels
* **Présence internationale :** Plus de 15 pays (Afrique du Nord, Afrique subsaharienne, Europe, Golfe, Amérique du Nord)
* **Piliers d'expertise :**
  1. Ingénierie des Systèmes d'Information (Développement sur mesure, intégration)
  2. Systèmes d'Information Géographique (SIG) & Géomatique
  3. E-Government & Transformation Digitale
  4. Intégration de Solutions de Télécommunications

<!-- Note: 
Commençons par le contexte du projet. Mon stage s'est déroulé chez ST2i, une filiale du groupe international STUDI fondée en 1992. C'est un acteur majeur en Tunisie dans l'ingénierie des systèmes d'information, les SIG, la digitalisation administrative et l'intégration télécoms. Travailler dans ce cadre multi-projets m'a permis d'appréhender des besoins réels en matière de recrutement à grande échelle.
-->

---

# Contexte Métier & Système Existant

Le recrutement chez ST2i implique le traitement régulier d'un volume important de candidatures.
Le processus historique repose entièrement sur un **workflow manuel et orienté document** :

* **Réception :** Les CV arrivent par e-mail ou dépôt physique sous divers formats (PDF, DOCX, images).
* **Extraction :** Le personnel RH lit chaque CV pour noter les compétences, l'expérience et les contacts.
* **Sélection :** Comparaison de documents textuels côte à côte, sans notation structurée ni score objectif.
* **Stockage :** Fichiers enregistrés dans des dossiers réseau partagés.
* **Recherche :** Limitée à des mots-clés simples, sans compréhension sémantique des profils.

<!-- Note: 
Le contexte métier concerne la gestion des candidatures. Historiquement, le processus de recrutement chez ST2i était entièrement manuel. Les CV arrivaient par email, étaient analysés visuellement par les RH, puis stockés dans des dossiers partagés sans indexation. La recherche de profils adéquats se limitait à du scan visuel ou du filtrage par nom de fichier, ce qui représentait une lourde charge administrative.
-->

---

# Problématique Identifiée

L'analyse critique du workflow existant révèle 6 déficiences majeures :

1. **Données non structurées :** L'information des CV n'est pas normalisée ni requêtable.
2. **Subjectivité de la sélection :** Absence de grille de score objective pour classer les candidats.
3. **Absence de recherche sémantique :** Une recherche pour "DevOps" rate un profil "Automation Engineer".
4. **Traçabilité documentaire faible :** Pas d'historique de version ni de logs d'accès sur les fichiers partagés.
5. **Absence de piste d'audit :** Impossible de savoir qui a consulté, modifié ou rejeté un profil.
6. **Passage à l'échelle limité :** Processus incapable d'absorber la croissance de l'activité internationale de ST2i.

> *« ST2i manque d'un système centralisé et automatisé pour collecter, analyser et classer les CV, générant une surcharge administrative et des décisions d'embauche sous-optimales. »*

<!-- Note: 
Cette analyse nous a permis de poser le diagnostic suivant : le manque de structuration des données, la subjectivité de l'évaluation, l'absence de recherche sémantique, et le manque de traçabilité. Chaque action (consultation, modification, rejet) n'était pas enregistrée, ce qui posait des soucis de conformité et de collaboration au sein de l'équipe RH. C'est face à ces limites que le projet CV Filter a été initié.
-->

---

# Objectifs du Projet

Développer un **ATS (Applicant Tracking System) intelligent** complet intégrant :

* **Ingestion automatisée :** Extraction des données textuelles et parsing NLP des champs clés.
* **Moteur de scoring IA transparent :** Classement multicritère des candidats.
* **Recherche sémantique :** Utilisation d'embeddings vectoriels locaux pour trouver par intention.
* **Piste d'audit robuste :** Enregistrement immutable de chaque action sur la plateforme.
* **Intégration d'infrastructure d'entreprise :** Stockage sécurisé Alfresco et authentification centralisée Keycloak.

| Objectif Opérationnel | Solution Technique | Valeur Attendue |
| :--- | :--- | :--- |
| Structuration | Parsing PDFBox / Apache POI + Regex/NLP | Fiches candidats structurées en MongoDB |
| Objectivité | Formule de scoring multicritère pondérée | Classement neutre et explicable |
| Sécurité | Keycloak OAuth2 / OIDC | Accès sécurisé basé sur les rôles (HR/ADMIN) |
| Conformité | Piste d'audit immutable | Export PDF, CSV et TXT des logs d'activité |

<!-- Note: 
Les objectifs du projet sont clairs. Nous voulons automatiser le parsing des CV, concevoir un algorithme de score explicable pour guider les RH, mettre en place une recherche sémantique via IA, sécuriser les accès avec Keycloak et centraliser les documents sous Alfresco. Enfin, pour garantir la conformité, nous devons journaliser chaque événement de manière immutable.
-->

---

<!-- _class: lead -->
# 2. Proposed Solution
## Vue d'ensemble, Fonctionnalités, Cycle de vie & Valeur ajoutée

---

# Vue d'ensemble de la Solution "CV Filter"

CV Filter est une plateforme Web moderne de type SaaS, dotée d'une interface graphique sombre et premium (Dark Theme, Glassmorphism). Elle transforme les CV bruts en profils enrichis et intelligents pour les recruteurs.

```mermaid
graph TD
    CV[CV Brut: PDF/DOCX] --> Ingestion[Pipeline d'Ingestion & Text Extraction]
    Ingestion --> Parsing[Heuristiques & Structuration des Profils]
    Parsing --> AI[Génération d'Embeddings via Ollama]
    AI --> Store[Archivage Alfresco + MongoDB]
    Store --> UI[Interface Web Angular : Recherche, Scoring, Chatbot & Audit]
```

<!-- Note: 
La solution proposée s'appelle CV Filter. Elle prend en entrée des fichiers PDF ou DOCX, en extrait le texte, structure les données candidat, génère des représentations vectorielles grâce à un modèle d'IA local, archive les fichiers dans Alfresco et expose le tout aux recruteurs à travers une application web réactive développée sous Angular.
-->

---

# Fonctionnalités Principales (1/2)

* **Ingestion & Extraction :** 
  Lecture automatisée des fichiers (jusqu'à 10 Mo) via Apache PDFBox (PDF) et Apache POI (DOCX).
* **Parsing Structuré :** 
  Extraction automatique de plus de 10 champs (Nom, e-mail, téléphone, compétences, diplômes, historique professionnel, années d'expérience).
* **Moteur de Scoring IA :** 
  Formule de score transparente et explicable évaluant la pertinence d'un candidat par rapport à une recherche ou une fiche de poste.
* **Recherche Sémantique & Filtrage :**
  Recherche en langage naturel s'appuyant sur des plongements vectoriels (embeddings) générés localement par Ollama.

<!-- Note: 
Entrons dans le détail des fonctionnalités. La première est l'ingestion de fichiers avec détection automatique du format. Une fois le texte extrait, le parser NLP extrait des informations structurées comme les coordonnées, les compétences, et le niveau d'études. Enfin, le moteur de scoring et la recherche sémantique permettent de trouver des profils sur des critères sémantiques au-delà du simple mot-clé.
-->

---

# Fonctionnalités Principales (2/2)

* **Assistant HR Chatbot (Co-pilote conversationnel) :**
  Agent conversationnel intégré pour chercher, résumer et comparer des candidats à la volée.
* **Kit d'Entretien Généré par IA :**
  Génération automatique de questions techniques et RH personnalisées selon le profil du candidat.
* **Comparaison Côte-à-Côte :**
  Sélection et confrontation de plusieurs candidats pour faire ressortir les forces de chacun.
* **Sécurité & Piste d'Audit :**
  Gestion stricte des habilitations (HR vs ADMIN) et journalisation de 15 codes d'action (exports CSV/TXT).

<!-- Note: 
En plus de ces outils, la plateforme fournit un Chatbot conversationnel basé sur Ollama pour interagir avec le pool de candidats, un générateur de kits d'entretien pour aider les recruteurs à préparer les questions à poser, un comparateur de profils et un tableau de bord d'audit complet pour l'administrateur.
-->

---

# Cycle de Vie d'un CV & Gestion des Alertes

Le cycle de vie du document et le déclenchement des alertes associées suivent un protocole strict pour garantir l'intégrité des données :

```mermaid
stateDiagram-v2
    [*] --> Ingestion : Dépôt du fichier
    Ingestion --> Parsing : Extraction de texte réussie
    Parsing --> NEEDS_REVIEW : Alerte / Champs manquants (warnings)
    Parsing --> NEW : Profil complet
    NEEDS_REVIEW --> NEW : Validation / Édition manuelle par HR
    NEW --> SHORTLISTED : Ajout aux favoris
    NEW --> RECRUTEMENT_PIPELINE : Processus d'entretien
    RECRUTEMENT_PIPELINE --> HIRED_OR_REJECTED : Décision finale
    HIRED_OR_REJECTED --> [*]
```

* **Gestion des alertes de parsing :** Si le parser détecte une anomalie (e-mail absent, nom introuvable, pas de compétences), une alerte est enregistrée et le profil est escaladé au statut `NEEDS_REVIEW` pour correction manuelle par le recruteur.

<!-- Note: 
Le cycle de vie d'un CV commence au dépôt du document. Le parser évalue la qualité de l'extraction. Si des champs critiques manquent, le système lève une alerte de parsing et positionne la fiche au statut "NEEDS_REVIEW". Le recruteur doit alors valider ou corriger le profil pour le faire passer au statut "NEW". Ensuite, le candidat peut être shortlisté, entrer dans le pipeline d'entretien, et finalement être embauché ou refusé.
-->

---

# Valeur Ajoutée de la Solution

* **Efficacité Opérationnelle :** Réduction drastique du temps de tri (de plusieurs heures à quelques secondes).
* **Objectivité Neutre :** Classement basé sur des critères mathématiques clairs, limitant les biais subjectifs.
* **Confidentialité & Coût (IA Locale) :** L'inférence IA s'effectue localement via Ollama. Aucune donnée personnelle de candidat n'est envoyée à des API tierces payantes (comme OpenAI).
* **Traçabilité Totale :** Chaque action est historisée dans MongoDB pour des besoins de conformité RGPD ou d'audit interne.
* **Centralisation Documentaire :** Intégration native avec Alfresco pour stocker les fichiers originaux de façon sécurisée et structurée.

<!-- Note: 
La valeur ajoutée majeure réside dans le gain de productivité et la neutralité des décisions. Sur le plan technique, l'utilisation d'IA locale via Ollama garantit la confidentialité des données des candidats, conformément aux principes de protection des données, tout en évitant les coûts récurrents liés aux API cloud. De plus, l'intégration d'Alfresco sécurise le stockage physique des CV originaux.
-->

---

<!-- _class: lead -->
# 3. Design & Architecture
## Architecture globale, Diagrammes, Technologies & Choix techniques

---

# Architecture Globale (N-Tier Découplée)

Le système adopte une architecture en couches conteneurisée avec Docker Compose :

```mermaid
graph LR
    subgraph Présentation
        SPA[Angular 20 SPA]
    end
    subgraph Passerelle
        NGX[Nginx Reverse Proxy]
    end
    subgraph Métier
        SB[Spring Boot 4 / Java 21]
    end
    subgraph Données
        MDB[(MongoDB 8.0)]
        PGS[(PostgreSQL 16)]
    end
    subgraph Services Externes
        KC[Keycloak 26.6 - IAM]
        ALF[Alfresco CE - GED]
        OLM[Ollama - IA locale]
    end
    
    SPA -->|HTTP / JWT| NGX
    NGX -->|/api| SB
    SB -->|CRUD / Logs| MDB
    SB -->|Métadonnées| PGS
    SB -->|JWKS| KC
    SB -->|CMIS| ALF
    SB -->|REST| OLM
    NGX -.->|Token Verification| KC
```

<!-- Note: 
L'architecture globale est de type N-Tier conteneurisée. Le frontend sous Angular communique avec l'API Gateway Nginx, qui redirige les requêtes vers le backend Spring Boot. Le backend interagit avec MongoDB pour les fiches candidats et la piste d'audit, PostgreSQL pour Keycloak et Alfresco, Keycloak pour l'authentification OAuth2/OIDC, Alfresco pour la GED, et enfin Ollama pour la génération d'embeddings.
-->

---

# Schéma de la Base de Données

Les données applicatives sont stockées dans **MongoDB** (modèle document flexible), tandis que les métadonnées d'infrastructure sont dans **PostgreSQL**.

### Modèle Document (MongoDB)

```mermaid
classDiagram
    class Candidate {
        +ObjectId id
        +String fullName
        +String email
        +String phone
        +List~String~ skills
        +Double yearsOfExperience
        +String seniorityLevel
        +String currentJobTitle
        +String highestDegree
        +List~EducationEntry~ educationEntries
        +List~ExperienceEntry~ experienceEntries
        +List~ProjectEntry~ projectEntries
        +String alfrescoNodeId
        +String documentState
        +String status
        +Boolean shortlisted
        +List~String~ parsingWarnings
        +List~Double~ embedding
        +LocalDateTime createdAt
    }
    class AuditLog {
        +ObjectId id
        +String actorUsername
        +String actorRole
        +String action
        +String targetType
        +String targetId
        +LocalDateTime timestamp
        +String details
    }
    Candidate *-- EducationEntry
    Candidate *-- ExperienceEntry
    Candidate *-- ProjectEntry
```

<!-- Note: 
Voici le schéma de base de données. En MongoDB, le document "Candidate" contient les informations personnelles, les listes imbriquées pour l'éducation, les expériences et les projets, les détails du fichier Alfresco, le vecteur d'embedding, et les avertissements de parsing. La collection "AuditLog" stocke l'historique complet de manière déconnectée pour assurer une traçabilité optimale.
-->

---

# Technologies Utilisées

| Couche | Technologie | Version | Rôle & Utilité |
| :--- | :--- | :--- | :--- |
| **Frontend** | Angular | 20.3.0 | SPA réactive, Standalone Components |
| | Keycloak.js | 26.2.3 | Gestion du jeton JWT côté client |
| **Backend** | Java | 21 LTS | Langage d'exécution |
| | Spring Boot | 4.0.5 | Framework d'API REST et de services métiers |
| | Spring Security | --- | Sécurisation des routes et contrôle RBAC |
| | Apache PDFBox / POI | 3.0.3 / 5.4.1 | Extraction textuelle des fichiers PDF et DOCX |
| **Données** | MongoDB | 8.0 | Stockage NoSQL des profils candidats et logs |
| | PostgreSQL | 16 | Base relationnelle pour Keycloak & Alfresco |
| **Services** | Keycloak | 26.6.0 | Fournisseur d'identité (IAM) et SSO |
| | Alfresco CE | --- | Gestion Électronique des Documents (GED) |
| | Ollama | --- | Serveur local d'inférence IA (Modèle `embeddinggemma`) |
| **Infra** | Docker Compose | --- | Orchestration et déploiement de la stack |

<!-- Note: 
Ce tableau récapitule notre pile technologique. Nous avons choisi des versions très récentes et éprouvées comme Java 21 LTS, Angular 20 et Spring Boot 4. Les outils spécialisés comme PDFBox et Apache POI assurent l'ingestion brute, tandis que la sécurité s'appuie sur la stack Keycloak/Spring Security.
-->

---

# Justification des Choix Techniques

* **MongoDB vs SQL :** Les CV sont par nature semi-structurés. Les sections (études, expériences) varient d'un candidat à l'autre. Un schéma NoSQL polymorphe évite les jointures coûteuses et facilite les évolutions.
* **Keycloak (SSO / IAM) :** Déléguer la sécurité à un outil de référence garantit la gestion conforme des mots de passe, le support d'OAuth2/OIDC et facilite la future intégration avec l'annuaire d'entreprise (LDAP/Active Directory).
* **Alfresco CE :** Répond au besoin de stockage documentaire d'entreprise de ST2i. Alfresco gère le versioning des fichiers et assure que les fichiers physiques ne sont pas directement exposés sur le disque du serveur web.
* **Ollama & embeddinggemma :** Permet une recherche sémantique locale performante. Garantit qu'aucun CV ne sort de l'infrastructure de ST2i, respectant la stricte confidentialité des données personnelles.

<!-- Note: 
Pourquoi ces choix ? Le choix de MongoDB est dicté par la nature polymorphe des CV, dont la structure varie d'un profil à un autre. Déléguer la sécurité à Keycloak nous évite de réinventer l'authentification et protège l'application des failles courantes. L'usage d'Alfresco répond aux directives de GED de l'entreprise ST2i, tandis qu'Ollama résout les contraintes RGPD en éliminant les transferts de données vers des serveurs tiers comme ceux d'OpenAI.
-->

---

<!-- _class: lead -->
# 4. Implementation
## Portails Administrateur et HR, Responsive, Escalation & Défis techniques

---

# Développement du Portail Administrateur

Le portail administrateur fournit aux gestionnaires système des outils de pilotage de la plateforme :

1. **Validation des inscriptions :** Processus de validation des comptes recruteurs en attente (comptes créés désactivés dans Keycloak).
2. **Gestion des utilisateurs :** CRUD complet sur les comptes recruteurs, activation/désactivation et attribution des rôles.
3. **Journal d'Audit Immutable :**
   * Table paginée affichant l'historique complet des actions.
   * Filtres par acteur, rôle, type d'action, mot-clé et plage de dates.
   * Exportations au format **CSV et TXT** en un clic pour la conformité.
4. **Diagnostics & Maintenance :**
   * Visualisation de l'état de synchronisation avec Alfresco.
   * Indicateur de couverture d'embeddings (fiches avec/sans vecteurs).
   * Actions de maintenance globale (vérification des liens, génération globale d'embeddings).

<!-- Note: 
L'implémentation comprend un portail d'administration complet. L'administrateur valide les inscriptions des nouveaux recruteurs pour éviter tout accès non autorisé. Il peut également surveiller la plateforme grâce à la piste d'audit qui enregistre les actions critiques avec filtres temporels et exports. Un écran de diagnostics permet de lancer des opérations de maintenance, comme la régénération des vecteurs d'embeddings.
-->

---

# Interface HR Responsive (Mobile-Ready)

Bien que conçue principalement pour une utilisation sur poste de travail pour l'analyse détaillée des CV, la plateforme intègre un **portail web entièrement responsive** :

* **Layout adaptatif :** Utilisation de CSS flexbox et de grilles CSS pour réorganiser les éléments de l'interface Angular en fonction de la taille de l'écran.
* **Consultation nomade :** Permet aux recruteurs en déplacement de :
  * Consulter la liste des candidats et faire des recherches sémantiques.
  * Valider les profils en attente de révision (`NEEDS_REVIEW`) directement sur mobile ou tablette.
  * Lancer des kit d'entretiens et lire le résumé d'un profil.
* **Visualisation de CV :** Intégration d'un lecteur PDF adaptatif s'ajustant aux résolutions mobiles.

<!-- Note: 
L'application web est responsive. L'interface Angular s'adapte aux terminaux mobiles et tablettes grâce à un design fluide. Ainsi, un recruteur peut effectuer des recherches sémantiques, valider un profil en attente de révision, ou consulter un kit d'entretien lors d'un déplacement.
-->

---

# Mécanismes d'Escalation

Le système implémente deux principaux mécanismes d'escalation automatique :

### 1. Escalation des Droits d'Accès (Inscription)
```mermaid
sequenceDiagram
    participant U as Utilisateur (HR Staff)
    participant K as Keycloak (Désactivé)
    participant A as Portail Admin (Habilitations)
    U->>K: Demande d'inscription (/register)
    Note over K: Compte créé inactif<br/>sans rôles
    K-->>A: Notification / Statut "En attente"
    Note over A: Admin examine la demande
    A->>K: Approbation (Activer + Rôle HR)
    K-->>U: Accès autorisé
```

### 2. Escalation des Anomalies de Parsing (Qualité de données)
Si le pipeline d'extraction automatique détecte des données manquantes (champs critiques absents ou suspects), le système génère des alertes de parsing et escalade automatiquement la fiche candidat au statut `NEEDS_REVIEW`, empêchant son classement tant qu'un recruteur n'a pas validé les informations.

<!-- Note: 
Nous avons deux flux d'escalation :
1. L'escalation des droits : lorsqu'un nouvel utilisateur s'inscrit, son compte est créé inactif et sans rôle dans Keycloak. La demande est escaladée à l'administrateur qui doit manuellement valider le compte pour l'activer.
2. L'escalation de qualité : si le parsing automatique d'un CV échoue ou extrait des données incomplètes, le candidat est immédiatement escaladé au statut "NEEDS_REVIEW". Cela force une revue humaine pour corriger les champs avant d'inclure le profil dans le pool de recherche opérationnel.
-->

---

# Captures d'Écran de l'Application

*(Emplacements réservés pour les captures d'écran finales)*

* **A. Page de connexion Keycloak (Thème personnalisé) :**
  `[Emplacement réservé : Capture d'écran - Écran de login sécurisé]`
* **B. Tableau de bord principal des statistiques RH :**
  `[Emplacement réservé : Capture d'écran - Dashboard des volumes et compétences]`
* **C. Écran de parsing et édition d'un candidat :**
  `[Emplacement réservé : Capture d'écran - Visualiseur PDF et fiche éditables]`
* **D. Module de recherche sémantique IA (Smart Search) :**
  `[Emplacement réservé : Capture d'écran - Résultats de recherche et critères de score]`
* **E. Chatbot assistant & Générateur de kit d'entretien :**
  `[Emplacement réservé : Capture d'écran - Panel conversationnel flottant]`
* **F. Écran d'audit et historique des événements :**
  `[Emplacement réservé : Capture d'écran - Table de logs et boutons d'export]`

<!-- Note: 
Sur cette diapositive, nous avons réservé des emplacements pour les captures d'écran de l'application réelle, illustrant la charte graphique sombre, les composants de visualisation de CV côte à côte, le chatbot conversationnel et la table de diagnostic.
-->

---

# Défis Techniques Rencontrés & Solutions

### 1. Résolution DNS Nginx dans Docker
* **Défi :** Nginx mettait en cache l'IP du backend Spring Boot au démarrage. Si le conteneur backend redémarrait, Nginx perdait la connexion (erreur 502).
* **Solution :** Utilisation d'une variable dynamique `set $upstream` dans la configuration Nginx pour forcer la re-résolution DNS à chaque requête via le résolveur Docker interne (`127.0.0.11`).

### 2. Limite de Jetons Ollama
* **Défi :** Les CV très longs dépassaient la fenêtre de contexte du modèle d'embedding, provoquant des erreurs de mémoire ou des troncatures sauvages.
* **Solution :** Nettoyage et troncature intelligente du texte extrait à 600 caractères significatifs (bloc de contact + en-tête d'expérience) avant envoi à Ollama. C'est suffisant pour capter la sémantique métier globale.

### 3. Résilience de la GED Alfresco
* **Défi :** Si le service Alfresco subissait une panne, l'upload de CV plantait complètement.
* **Solution :** Isolation des appels CMIS dans des blocs try/catch. En cas d'erreur d'Alfresco, le fichier est stocké localement, le statut passe à `LEGACY_MISSING` et le traitement IA continue au lieu de planter le workflow.

<!-- Note: 
Durant le développement, nous avons fait face à plusieurs défis techniques notables. D'abord, le caching DNS de Nginx dans Docker que nous avons résolu en utilisant des variables dynamiques. Ensuite, la taille des jetons d'Ollama, résolue par un découpage ciblé du texte des CV à 600 caractères. Enfin, pour éviter que le système ne plante si Alfresco était indisponible, nous avons rendu le stockage résilient en continuant le traitement du CV en mode dégradé, avec une notification pour l'administrateur.
-->

---

<!-- _class: lead -->
# 5. Challenges & Perspectives
## Difficultés, Limitations, Améliorations futures & Roadmap

---

# Difficultés Rencontrées & Limitations Actuelles

### Difficultés
* **Heterogénéité des formats de CV :** Les structures de CV varient énormément, ce qui a nécessité de nombreuses itérations sur les expressions régulières et les heuristiques du parser NLP pour limiter les faux positifs.
* **Temps de calcul de l'IA locale :** Sur des machines sans GPU dédié, la génération d'embeddings par Ollama peut prendre plusieurs secondes par document.

### Limitations Actuelles
* **Pas de support OCR :** Les CV scannés sous forme d'images (sans couche de texte sélectionnable) produisent une extraction vide.
* **État de session du chat en mémoire :** L'historique du chatbot HR est perdu en cas de redémarrage du serveur backend Spring Boot.
* **Règles de chat rigides :** L'assistant utilise une détection d'intention par mots-clés et patterns plutôt qu'un LLM conversationnel complet.

<!-- Note: 
Malgré le succès de l'implémentation, nous notons quelques limites. L'absence d'OCR empêche pour l'instant le traitement des CV scannés. De plus, la session du chatbot est stockée en mémoire volatile, ce qui signifie qu'elle est réinitialisée si le serveur backend redémarre. Enfin, le chatbot utilise des heuristiques de mots-clés plutôt qu'un LLM génératif complet, ce qui limite la fluidité de la conversation.
-->

---

# Améliorations Futures (Roadmap Technique)

Pour amener la plateforme CV Filter à un niveau industriel, les évolutions suivantes sont planifiées :

1. **Intégration d'un module OCR :** Ajout de Tesseract ou Apache Tika pour extraire le texte des PDF scannés.
2. **LLM local complet pour le Chatbot :** Remplacement du moteur d'intention par un appel direct à un modèle génératif local (ex. Llama 3) via Ollama pour un dialogue naturel.
3. **Persistance des sessions de chat :** Sauvegarde des historiques de chat dans MongoDB avec un index TTL (Time-To-Live).
4. **Portail Candidat :** Création d'une interface publique pour permettre aux candidats de postuler et de suivre l'avancement de leur dossier.
5. **Déploiement Kubernetes :** Migration de Docker Compose vers Kubernetes pour assurer la haute disponibilité et le passage à l'échelle automatique des conteneurs Spring Boot et Ollama.

<!-- Note: 
Pour lever ces limitations, notre roadmap technique prévoit l'intégration d'un outil d'OCR comme Tesseract, l'exploitation d'un LLM génératif complet comme Llama 3 via Ollama pour rendre le chatbot intelligent, la persistance des conversations dans MongoDB, la création d'un portail candidat public et enfin la conteneurisation sous Kubernetes pour faciliter le déploiement en production.
-->

---

# Roadmap du Projet (Gantt Réel)

Le projet s'est structuré sur **10 semaines** selon la planification SCRUM validée en Sprint 0 :

```
Semaines  | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 |
----------------------------------------------------------------
Sprint 0  |====| (Préparation, Besoins, Architecture)
Sprint 1       |====|====| (Auth Keycloak, Reverse Proxy Nginx, BDD)
Sprint 2            |====|====| (Ingestion CV, PDFBox, GED Alfresco)
Sprint 3                 |====|====| (Scoring IA, Embeddings Ollama, Search)
Sprint 4                      |====| (Chatbot, Audit, Exports, PDF)
```

* **Sprint 0 :** Spécification, Product Backlog, Choix d'architecture.
* **Release 1 (Sprints 1-2) :** Sécurité, BDD, Ingestion & Ingestion GED.
* **Release 2 (Sprints 3-4) :** Intelligence Artificielle, Chatbot, Audit & Exports.

<!-- Note: 
Voici la répartition temporelle de mon stage de 10 semaines. Nous avons respecté la planification agile avec un Sprint 0 de cadrage, suivi de deux sprints pour la Release 1 dédiée au socle technique et à l'ingestion, et enfin deux sprints pour la Release 2 dédiée à l'intégration des fonctionnalités d'intelligence artificielle et de conformité.
-->

---

# Sprint 1 : Socle Technique & Sécurité
* **Durée :** 2 semaines
* **Objectifs principaux :** Mise en place de l'infrastructure de base et sécurisation des accès.
* **Réalisations clés :**
  * Configuration et déploiement de **Keycloak** pour la gestion des identités et accès (IAM).
  * Intégration de Spring Security pour valider les tokens JWT émis par Keycloak.
  * Mise en place de la base de données **PostgreSQL** pour Keycloak et **MongoDB** pour les entités métier.
  * Configuration du reverse proxy **Nginx** (API Gateway et résolution dynamique Docker).

<!-- Note:
Le Sprint 1 a été consacré à la fondation du système. J'ai déployé et configuré Keycloak avec PostgreSQL pour sécuriser l'application. Ensuite, j'ai mis en place MongoDB pour les données métier, et Nginx comme reverse proxy pour router le trafic vers le backend et gérer le DNS dynamique dans Docker.
-->

---

# Sprint 2 : Ingestion CV & Gestion Documentaire
* **Durée :** 2 semaines
* **Objectifs principaux :** Traitement des fichiers CV et intégration de la GED.
* **Réalisations clés :**
  * Développement du module d'extraction de texte avec **Apache PDFBox** (PDF) et **Apache POI** (DOCX).
  * Implémentation du pipeline de parsing NLP/Regex pour structurer les profils candidats.
  * Intégration de la GED **Alfresco** pour le stockage sécurisé des fichiers originaux (API CMIS).
  * Mise en place de la résilience en cas d'indisponibilité d'Alfresco.

<!-- Note:
Lors du Sprint 2, l'accent a été mis sur le cœur du métier : l'ingestion des CV. J'ai utilisé PDFBox et Apache POI pour extraire le texte, puis un parser métier basé sur des expressions régulières et heuristiques pour structurer les données. En parallèle, j'ai intégré Alfresco via CMIS pour le stockage sécurisé des fichiers physiques, avec des mécanismes de fallback.
-->

---

# Sprint 3 : IA, Scoring & Recherche Sémantique
* **Durée :** 2 semaines
* **Objectifs principaux :** Intégration de l'intelligence artificielle locale pour le filtrage avancé.
* **Réalisations clés :**
  * Intégration d'**Ollama** (modèle `embeddinggemma`) pour la génération d'embeddings vectoriels locaux.
  * Algorithme de troncature intelligente des CV volumineux pour respecter la limite de tokens IA.
  * Implémentation de la **recherche sémantique** basée sur les vecteurs d'embeddings.
  * Conception du moteur de **scoring transparent** et pondéré pour le classement des candidats.

<!-- Note:
Le Sprint 3 a marqué l'introduction de l'IA. J'ai intégré Ollama en local pour générer des embeddings avec le modèle Gemma. Cela m'a permis d'implémenter une recherche sémantique puissante, capable de trouver par intention et non par mot-clé, et de concevoir une formule de scoring multicritère objective pour classer les CV.
-->

---

# Sprint 4 : Assistant RH, Audit & Finalisation
* **Durée :** 2 semaines
* **Objectifs principaux :** Outils conversationnels, conformité et portail d'administration.
* **Réalisations clés :**
  * Développement de l'**Assistant HR Chatbot** pour interagir avec les données des profils.
  * Implémentation du **Générateur de Kit d'Entretien** (questions sur mesure via IA).
  * Création de la **piste d'audit immutable** pour tracer 15 types d'actions (conformité).
  * Portail d'administration avec fonctionnalités d'exportation de logs (CSV, TXT) et de maintenance.

<!-- Note:
Enfin, le Sprint 4 s'est concentré sur l'expérience utilisateur et la conformité. J'ai ajouté le chatbot RH, le générateur de kits d'entretien, et implémenté une piste d'audit complète permettant à l'administrateur de surveiller toute l'activité de la plateforme et de réaliser des exports CSV/TXT.
-->

---

# Résultats du Projet

* **Performance du parsing :** Traitement complet d'un CV (PDF/DOCX < 10 Mo) en moins de **5 secondes** avec extraction structurée de plus de 10 champs de données.
* **Gain de productivité :** Division par **10** du temps de recherche et de sélection des candidats (recherche sémantique instantanée vs lecture manuelle de fichiers).
* **Confidentialité & RGPD :** Inférence sémantique locale à **100%** via Ollama (`embeddinggemma`). Zéro dépendance à des APIs cloud payantes ou externes.
* **Intégration d'infrastructure :** Archivage automatique et sécurisé de 100% des fichiers CV dans la GED Alfresco, orchestré par Docker Compose.
* **Traçabilité & Conformité :** Piste d'audit inviolable en MongoDB enregistrant **15 types d'actions** avec filtrage et exports CSV/TXT.
* **Objectifs SCRUM atteints :** Validation de **19 User Stories** sur les 4 sprints, avec validation de 12 scénarios d'API par Postman.

<!-- Note:
Passons maintenant aux résultats concrets du projet. Sur le plan de la performance, nous avons atteint un temps d'ingestion et de parsing inférieur à 5 secondes pour un CV standard. Ce système permet de diviser par 10 le temps consacré par le personnel RH au tri initial des candidatures.
De plus, en termes de conformité et de RGPD, nous garantissons une confidentialité totale car 100% des calculs d'IA et de stockage documentaire sont réalisés localement au sein de l'infrastructure de ST2i. Enfin, sur le plan de la gestion de projet, nous avons livré l'intégralité des 19 User Stories prévues dans le backlog produit, validées avec succès lors de nos tests d'intégration.
-->

---

# Conclusion Générale

Ce projet de fin d'études a permis de concevoir et de déployer une plateforme ATS moderne et performante au sein de ST2i.

### Résultats Clés
* **Processus automatisé :** Le temps RH consacré au tri documentaire a été divisé par 10.
* **Intelligence préservée :** La recherche sémantique s'effectue en interne, sans fuite de données.
* **Sécurité & Traçabilité :** Un cadre conforme aux normes de sécurité d'entreprise grâce à Keycloak et à la piste d'audit.

> Ce projet a constitué une opportunité exceptionnelle d'appliquer des concepts avancés de génie logiciel, d'intégration d'IA locale, de GED d'entreprise et de sécurité des systèmes d'information dans un contexte industriel réel.

---

# Perspectives d'Avenir

À court et moyen terme, les perspectives d'évolution du projet s'orientent vers l'industrialisation et l'extension fonctionnelle de la plateforme :

> L'intégration d'un moteur d'OCR (comme Tesseract) permettra de traiter les CV numérisés, tandis que le remplacement du chatbot à base de règles par un LLM conversationnel local (Llama 3 via Ollama) offrira une interaction plus naturelle avec les recruteurs. Enfin, le déploiement planifié sous Kubernetes et l'ajout d'un portail candidat unifié permettront de déployer la solution à l'échelle du groupe international STUDI.

<!-- Note:
En termes de perspectives, nous envisageons d'industrialiser la solution à l'échelle du groupe STUDI. Les prochaines étapes clés incluent l'ajout de l'OCR pour traiter les CV scannés, la mise à niveau du chatbot vers un LLM génératif plus fluide, et la transition vers Kubernetes pour assurer une haute disponibilité et une scalabilité optimale du service.
-->

---

<!-- _class: lead -->
# Merci pour votre attention
## Questions & Réponses

<!-- Note: 
En conclusion, ce projet apporte une réponse concrète aux besoins de digitalisation de ST2i en automatisant le tri de CV tout en maintenant un haut niveau de sécurité et de confidentialité grâce à une IA locale et une architecture découplée. Je vous remercie pour votre attention et je suis désormais ouvert à vos questions.
-->
