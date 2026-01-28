---
stepsCompleted: ['step-e-01-discovery', 'step-e-02-review', 'step-e-03-edit']
inputDocuments: ['_bmad-output/analysis/brainstorming-session-2026-01-20.md']
workflowType: 'prd'
workflow: 'edit'
lastEdited: '2026-01-27'
editHistory:
  - date: '2026-01-27'
    changes: 'Updated project-type, functional and non-functional requirements to specify bilingual support (French primary, English secondary).'
classification:
  projectType: "Hybrid (Web + Mobile App)"
  domain: "E-commerce & Fintech"
  complexity: "High"
  projectContext: "greenfield"
---

# Product Requirements Document - market online 2

**Author:** Steve
**Date:** 2026-01-20

## 1. Executive Summary

**Product Vision:**
An integrated "Trust & Logistics" ecosystem for Kinshasa and major RDC cities, combining a multi-vendor marketplace, last-mile delivery, and secure escrow payments. The goal is to digitize informal commerce by solving the "Trust Gap" between buyers, sellers, and independent couriers.

**Core Differentiator:**
Unlike simple classifieds (Jiji) or pure logistics (Yango), "Market Online 2" secures both the goods and the money through a unique **Double Handshake** (QR Code chain of custody) and **Floating Debt** model, enabling secure C2C/B2C transactions even for unbanked actors. The platform employs a **Unified Onboarding** strategy: simple access for everyone as a buyer, with friction-free progressive activation for sellers and couriers.

**Target Audience:**
*   **Buyers:** Urban residents fearing scams, seeking convenience and security. (Default role for all users).
*   **Sellers:** Shop owners needing broader reach without logistics headaches. (Activated role).
*   **Couriers:** Young motorists with assets (bike) but little capital, seeking flexible income. (Activated role).

## 2. Success Criteria

### User Success
*   **Acheteur (Buyer):** Reçoit exactement ce qu'il a commandé ou est remboursé instantanément (fin de la peur de l'arnaque). Inscription en < 30 secondes.
*   **Vendeur (Seller):** Reçoit des commandes sans avoir à tenir un inventaire temps réel complexe. Activation fluide du statut "Pro" depuis le compte acheteur.
*   **Livreur (Courier):** Peut commencer à gagner de l'argent rapidement après validation de son profil.

### Business Success
*   **Taux de succès des livraisons :** > 90% (grâce à la validation QR et la vérification de disponibilité).
*   **Taux de Conversion (Activation) :** > 15% des utilisateurs activent un profil Vendeur ou Livreur.
*   **Adoption Mobile Money :** > 50% des transactions (vs Cash) pour sécuriser les flux.
*   **Fraude :** < 1% des transactions (pertes sèches dues aux vols livreurs ou arnaques acheteurs).
*   **Adoption Locale :** Le système gère efficacement la réalité du Cash tout en poussant vers le digital.

### Technical Success
*   **Latence :** Scan QR Code < 2s de traitement (doit fonctionner avec une connexion 3G instable).
*   **Intégrité Financière :** Zéro perte de fonds dans le système Escrow. Auditabilité totale des transactions.
*   **Fiabilité Mobile :** Fonctionnement robuste de l'app sur des terminaux Android entrée de gamme.

### Measurable Outcomes
*   **Confiance :** Réduction drastique des réclamations pour "colis non reçu" ou "non conforme" grâce au Double Handshake.
*   **Liquidité :** Temps moyen de déblocage des fonds pour le vendeur < 24h après livraison.
*   **Engagement :** Taux de rétention des livreurs > 60% après 3 mois.

## 3. Product Scope

### MVP - Minimum Viable Product (Phase 1)
**Focus:** "Trust & Transaction First" - Transaction sécurisée de la commande à la livraison.

*   **Core Interfaces :** Mobile App (Unified App for Buyer/Courier) + Web Dashboard (Seller/Admin).
*   **Trust System :** Système QR Code (Double Handshake : Vendeur->Livreur, Livreur->Acheteur).
*   **Finance :** Intégration Mobile Money, Escrow System, Wallet Utilisateur, Dette Flottante.
*   **Logistique MVP :** Assignation basique (Rayon 5km), Tracking GPS Temps Réel.
*   **Gestion Stock :** Mode "Availability Check" (Confirmation post-commande).
*   **Communication :** Chat In-App (Texte) pour Vendeur-Acheteur et Livreur-Client.

### Growth Features (Phase 2 - Months 4-9)
*   **Logistique Intelligente :** Algorithme de tournée (Multi-pickup/drop), Gestion de flotte.
*   **Marketing :** Codes promo, Parrainage, Notifications marketing ciblées.
*   **Vendeur Pro :** App Vendeur Native dédiée, Gestion de stock avancée.
*   **Communication :** Appels VoIP in-app.

### Vision (Phase 3 - Future)
*   **Écosystème Complet :** "Super App" du commerce local (Services + Biens).
*   **Fintech Étendue :** Micro-crédit Vendeur/Livreur sur historique.
*   **Logistique Avancée :** Flotte autonome, Véhicules Lourds B2B.
*   **Expansion :** Lancement à Kisangani.

## 4. User Journeys

### 1. Acheteur : "L'achat inquiet mais rassuré"
**Persona :** *Sarah, 28 ans, employée de bureau.*
*   **Situation :** A besoin d'un nouveau téléphone, craint les arnaques fréquentes en ligne.
*   **Journey :** Télécharge l'app -> S'inscrit (Tel/Password) -> Navigue sur le catalogue -> Trouve iPhone 12 -> Paie via Mobile Money (Fonds en Escrow) -> Reçoit QR code unique -> Suit livreur -> Inspecte colis -> Présente QR au livreur -> **Transaction Validée**.
*   **Outcome :** Reçoit notif "Transaction complétée". Consulte historique sur Dashboard.

### 2. Vendeur : "La gestion sans stress"
**Persona :** *Moussa, 35 ans, commerçant électronique.*
*   **Situation :** Utilisateur existant (Acheteur), possède une boutique physique et veut vendre.
*   **Journey :** Va dans "Profil" -> Clique "Devenir Vendeur" -> Remplit infos boutique & Upload ID -> Attend validation (24h) -> Reçoit notif "Compte Vendeur Activé".
*   **Selling Journey :** Reçoit notif "Nouvelle commande" -> Vérifie rayon -> Clique "Confirmer Disponibilité" -> Livreur arrive -> Scanne QR du livreur (Transfert responsabilité) -> Reçoit notif "Livraison réussie" -> Fonds débloqués sur Wallet.
*   **Outcome :** Vente réalisée sans gestion de stock complexe. Dashboard financier à jour.

### 3. Livreur : "L'opportunité sans capital"
**Persona :** *Junior, 22 ans, étudiant motorisé.*
*   **Situation :** Utilisateur existant (Acheteur), veut travailler avec sa moto.
*   **Journey :** Va dans "Profil" -> Clique "Devenir Livreur" -> Upload infos véhicule & ID -> Attend validation -> Reçoit notif "Compte Livreur Activé".
*   **Delivery Journey :** Passe "En Ligne" -> Accepte course -> Va chez Moussa -> Scanne colis (Dette Flottante activée) -> Livre chez Sarah -> Scanne QR Sarah -> **Dette effacée + Gain crédité**.
*   **Outcome :** Gains immédiats visibles sur Dashboard. Progression vers statut "Platine".

### 4. Admin/Support : "Le Juge de Paix"
**Persona :** *Admin Operator.*
*   **Situation :** Litige sur une course ou Validation de nouveaux comptes.
*   **Journey (Validation) :** Reçoit alerte "Nouveau Vendeur/Livreur" -> Vérifie documents (KYC) -> Approuve/Rejette le compte.
*   **Journey (Litige) :** Reçoit alerte "Litige" -> Consulte "Timeline de Preuve" (Logs GPS, Scans, Horodatage) -> Tranche le litige (Remboursement/Paiement) -> Ferme ticket.

## 5. Domain-Specific Requirements (Fintech & Logistics RDC)

### Compliance & Regulatory
*   **KYC (Know Your Customer) :** Obligatoire pour l'Activation Vendeur/Livreur (ID valide). Lite pour Acheteurs (Phone Verification).
*   **Multi-Devise :** Support natif Franc Congolais (CDF) et Dollar Américain (USD). Taux de change géré.

### Technical Constraints
*   **Connectivity :** "Offline-First" architecture critical for low-bandwidth areas. Asynchronous sync.
*   **Geography :** GPS Pin-drop mandatory due to imprecise address systems. Visual landmarks support.

### Security
*   **Device Integrity :** Block rooted devices/mock locations for Courier operations.
*   **Escrow Logic :** Strict state machine for funds (Locked -> In Transit -> Released).

## 6. Innovation & Novel Patterns

### Detected Innovations
*   **Unified Graph User Model:** All users are Buyers first; roles are attribute layers added via Progressive Activation.
*   **Trust Protocol "Double Handshake":** Cryptographic chain of custody via physical QR scans replaces paper signatures.
*   **Financial Inclusion "Floating Debt":** Platform covers stock cost strictly during transit time to enable unbanked couriers.
*   **"Availability Check" Workflow:** Asynchronous stock confirmation tailored to informal markets.

### Validation Approach
*   **Wizard of Oz Test:** Manual simulation of QR handshake in Kinshasa markets.
*   **Financial Pilot:** 100-trip test to verify "Floating Debt" loss rates vs commissions.
*   **Onboarding Funnel A/B Test:** Test conversion rates of "Instant Buyer" vs "Upfront Selection".

## 7. Project-Type Requirements (Hybrid Web + Mobile)

### Technical Architecture
*   **Backend:** Django (Python) + DRF + PostgreSQL + Redis/Celery (Async Tasks) + Django Channels (WebSockets).
*   **Frontend Web:** Next.js (React) + ShadcnUI + TailwindCSS + **i18n support (e.g., next-intl)**.
*   **Mobile:** Capacitor wrapping Next.js code for Native Android/iOS Apps.
*   **Deployment:** Dockerized containers.

### Mobile Specifics (Capacitor)
*   **Native Plugins:** Camera (QR), Geolocation (Background GPS), Push Notifications.
*   **Offline Data:** TanStack Query with local persistence.

## 8. Functional Requirements (Capability Contract)

### Authentication & User Management
*   **FR-AUTH-1:** Register via Email OR Phone Number + Password (Simple Unified Sign-up).
*   **FR-AUTH-2:** OTP Verification for Phone/Email (Security check).
*   **FR-SYS-1 (Language):** System supports UI toggling between French (Default) and English.
*   **FR-SYS-2 (Localization):** All system notifications and static text must be localizable.
*   **FR-ACT-1 (Seller Activation):** Workflow to request Seller status, including Store Details and KYC document upload.
*   **FR-ACT-2 (Courier Activation):** Workflow to request Courier status, including Vehicle Details and KYC document upload.
*   **FR-AUTH-4:** Admin validation workflow for Seller/Courier activation requests.

### Dashboard & Analytics
*   **FR-DASH-1 (Seller):** View active orders, sales history, wallet balance, performance stats.
*   **FR-DASH-2 (Courier):** View daily earnings, trip history, Trust Score, distance traveled.
*   **FR-DASH-3 (Admin):** Global view of transactions, active users, disputes.

### Marketplace & Catalog
*   **FR-CAT-1:** CRUD Products (Photos, Desc, Price CDF/USD).
*   **FR-CAT-2:** Search & Filter products.
*   **FR-AVAIL-1:** Explicit "Confirm Availability" action for Sellers.

### Logistics & Tracking
*   **FR-LOG-1:** Proximity-based dispatching algorithm (5km radius).
*   **FR-TRACK-1:** Real-time GPS tracking of Courier for Buyer/Seller.
*   **FR-HAND-1:** Integrated QR Scanner for Double Handshake validation.

### Fintech & Payments
*   **FR-PAY-1:** Mobile Money API integration (M-Pesa, Airtel, Orange).
*   **FR-ESCROW-1:** Escrow logic holding funds until delivery confirmation.
*   **FR-WALLET-1:** Internal Ledger/Wallet for every user.
*   **FR-DEBT-1:** Temporary "Floating Debt" management for active courier trips.

### Communication
*   **FR-CHAT-1:** Contextual In-App Chat (Order-based).
*   **FR-NOTIF-1:** Real-time Push Notifications for all workflow states.

## 9. Non-Functional Requirements (NFRs)

### Performance & Efficiency
*   **NFR-PERF-1 (Offline Tolerance):** Critical actions (Pickup/Scan) must work offline and sync later.
*   **NFR-PERF-2 (Latency):** Push notifications delivery < 5s on 4G.
*   **NFR-EFF-1 (Data):** Strict data minimization (WebP, caching) for user cost savings.
*   **NFR-EFF-2 (Battery):** Background GPS < 15% battery/hour.

### Security
*   **NFR-SEC-1 (Integrity):** Refuse execution on rooted devices/mock locators.
*   **NFR-SEC-2 (Encryption):** AES-256 for PII/Tokens at rest.
*   **NFR-AUDIT-1:** Immutable financial transaction logs.

### Scalability & Reliability
*   **NFR-SCALE-1:** Support 1000 concurrent WebSocket connections.
*   **NFR-REL-1:** 99.9% Availability target during business hours.

### Usability
*   **NFR-UX-1:** Interface primarily in Standard French, with complete English support as a secondary language (i18n ready).
*   **NFR-UX-2 (Localization):** All static UI text, error messages, and notifications must be available in both languages.
