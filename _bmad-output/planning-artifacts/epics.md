---
stepsCompleted: ['req-extraction', 'epic-design', 'story-creation', 'final-validation']
inputDocuments: ['_bmad-output/planning-artifacts/prd.md', '_bmad-output/planning-artifacts/architecture.md']
---

# market online 2 - Epic Breakdown

## Overview

This document provides the complete epic and story breakdown for market online 2, decomposing the requirements from the PRD, UX Design if it exists, and Architecture requirements into implementable stories.

## Requirements Inventory

### Functional Requirements

FR-AUTH-1: Register via Email + Phone Number.
FR-AUTH-2: Email OTP for verification (MVP cost saving).
FR-AUTH-3: KYC Upload (ID Card) for Sellers/Couriers.
FR-AUTH-4: Admin validation workflow for Seller/Courier accounts.
FR-DASH-1 (Seller): View active orders, sales history, wallet balance, performance stats.
FR-DASH-2 (Courier): View daily earnings, trip history, Trust Score, distance traveled.
FR-DASH-3 (Admin): Global view of transactions, active users, disputes.
FR-CAT-1: CRUD Products (Photos, Desc, Price CDF/USD).
FR-CAT-2: Search & Filter products.
FR-AVAIL-1: Explicit "Confirm Availability" action for Sellers.
FR-LOG-1: Proximity-based dispatching algorithm (5km radius).
FR-TRACK-1: Real-time GPS tracking of Courier for Buyer/Seller.
FR-HAND-1: Integrated QR Scanner for Double Handshake validation.
FR-PAY-1: Mobile Money API integration (M-Pesa, Airtel, Orange).
FR-ESCROW-1: Escrow logic holding funds until delivery confirmation.
FR-WALLET-1: Internal Ledger/Wallet for every user.
FR-DEBT-1: Temporary "Floating Debt" management for active courier trips.
FR-CHAT-1: Contextual In-App Chat (Order-based).
FR-NOTIF-1: Real-time Push Notifications for all workflow states.

### NonFunctional Requirements

NFR-PERF-1 (Offline Tolerance): Critical actions (Pickup/Scan) must work offline and sync later.
NFR-PERF-2 (Latency): Push notifications delivery < 5s on 4G.
NFR-EFF-1 (Data): Strict data minimization (WebP, caching) for user cost savings.
NFR-EFF-2 (Battery): Background GPS < 15% battery/hour.
NFR-SEC-1 (Integrity): Refuse execution on rooted devices/mock locators.
NFR-SEC-2 (Encryption): AES-256 for PII/Tokens at rest.
NFR-AUDIT-1: Immutable financial transaction logs.
NFR-SCALE-1: Support 1000 concurrent WebSocket connections.
NFR-REL-1: 99.9% Availability target during business hours.
NFR-UX-1: Interface in Standard French.

### Additional Requirements

- **Starter Template:** Custom Manual Implementation (Turborepo Monorepo).
- **Structure:** `apps/api` (Django 6.0), `apps/web` (Next.js 16 + Capacitor 7.x).
- **Database:** PostgreSQL (Primary), Redis (Cache/Broker), SQLite (Offline Mobile).
- **Auth:** JWT via Djoser/SimpleJWT.
- **Real-time:** Django Channels (WebSockets).
- **Mobile Specifics:** Capacitor Camera & Geolocation plugins; Offline-first via TanStack Query.
- **Deployment:** Docker Compose on VPS.
- **API:** OpenAPI 3.0 auto-generation via `drf-spectacular`.

### FR Coverage Map

FR-AUTH-1: Epic 1 - Register via Email + Phone Number
FR-AUTH-2: Epic 1 - Email OTP for verification
FR-AUTH-3: Epic 1 - KYC Upload (ID Card)
FR-AUTH-4: Epic 1 - Admin validation workflow
FR-CAT-1: Epic 2 - CRUD Products
FR-CAT-2: Epic 2 - Search & Filter products
FR-AVAIL-1: Epic 2 - Explicit "Confirm Availability"
FR-LOG-1: Epic 2 - Proximity-based dispatching
FR-TRACK-1: Epic 3 - Real-time GPS tracking
FR-HAND-1: Epic 3 - Integrated QR Scanner
FR-CHAT-1: Epic 3 - Contextual In-App Chat
FR-NOTIF-1: Epic 3 - Real-time Push Notifications
FR-PAY-1: Epic 4 - Mobile Money API integration
FR-ESCROW-1: Epic 4 - Escrow logic holding funds
FR-WALLET-1: Epic 4 - Internal Ledger/Wallet
FR-DEBT-1: Epic 4 - Floating Debt management
FR-DASH-1: Epic 5 - Seller Dashboard
FR-DASH-2: Epic 5 - Courier Dashboard
FR-DASH-3: Epic 5 - Admin Dashboard

## Epic List

## Epic List

### Epic 1: Trust & Identity Foundation
**Goal:** "Je peux m'inscrire et prouver qui je suis pour accéder à la plateforme de confiance."
**FRs covered:** FR-AUTH-1, FR-AUTH-2, FR-AUTH-3, FR-AUTH-4

### Epic 2: Marketplace Core & Logistics Setup
**Goal:** "En tant que vendeur, je peux établir mon catalogue et ma zone d'action. En tant qu'acheteur, je peux trouver des produits."
**FRs covered:** FR-CAT-1, FR-CAT-2, FR-AVAIL-1, FR-LOG-1

### Epic 3: Transaction Protocol & Double Handshake
**Goal:** "Nous pouvons exécuter une commande de bout en bout avec une preuve de passage de responsabilité physique sécurisée."
**FRs covered:** FR-TRACK-1, FR-HAND-1, FR-CHAT-1, FR-NOTIF-1

### Epic 4: Fintech, Escrow & Floating Debt
**Goal:** "Mon argent est sécurisé pendant le trajet et je suis payé instantanément après la livraison sans risque."
**FRs covered:** FR-PAY-1, FR-ESCROW-1, FR-WALLET-1, FR-DEBT-1

### Epic 5: Dashboards & System Visibility
**Goal:** "Je peux suivre mes gains, mes performances et gérer mes litiges."
**FRs covered:** FR-DASH-1, FR-DASH-2, FR-DASH-3

## Epic 1: Trust & Identity Foundation

**Goal:** "Je peux m'inscrire et prouver qui je suis pour accéder à la plateforme de confiance."

### Story 1.0: Internationalization & Localization Engine

As a Developer,
I want to set up the i18n infrastructure for Next.js and Django,
So that the entire platform can seamlessly switch between French and English.

**Acceptance Criteria:**

**Given** The project is initialized
**When** I configure `next-intl` (Frontend) and `django-modeltranslation` or standard i18n (Backend)
**Then** All static text in the UI is loaded from translation files
**And** The API accepts `Accept-Language` headers
**And** Error messages from the backend are returned in the requested language
**And** The default language is set to French (fr-CD)

### Story 1.1: Project Initial Setup

As a Developer,
I want to initialize the Monorepo structure with Django, Next.js, and Capacitor,
So that I have a foundation to build the features upon.

**Acceptance Criteria:**

**Given** The development environment is ready
**When** I run the initialization scripts
**Then** A Turborepo structure is created with `apps/api` (Django) and `apps/web` (Next.js)
**And** Docker Compose spins up Postgres and Redis successfully
**And** The Capacitor context is initialized in `apps/web`
**And** The application runs locally with `npm run dev`

### Story 1.1b: Design System & UI Kit Setup

As a Developer,
I want to configure the visual design foundation (Colors, Fonts, Spacing) and install the component library,
So that all future UI development follows the "Premium Utility" design specification.

**Acceptance Criteria:**

**Given** The Next.js app is initialized
**When** I configure TailwindCSS with the `ux-design-specification.md` tokens
**Then** I have defined the Color Palette (Trust Emerald, Obsidian Slate, Alert Amber)
**And** I have configured the Fonts (Inter for body, Outfit for headings)
**And** I have initialized Shadcn UI with the correct base settings
**And** I have created the core `globals.css` with the custom utility classes (glassmorphism)

### Story 1.2: Unified User Registration & Activation
 
 As a User (Buyer/Future Seller/Future Courier),
 I want to register simply as a Buyer first, choosing my preferred language, and then activate my Seller or Courier specific profile later,
 So that I can start using the platform immediately with minimal friction in my native language.
 
 **Acceptance Criteria:**
 
 **Given** I am launching the app for the first time
 **When** I see the Splash Screen
 **Then** I am prompted to select my language (Français / English)
 **And** The app interface updates immediately to the selected language
 
 **Given** I am a guest on the registration page
 **When** I submit my Email or Phone number + Password
 **Then** A standard "Buyer" account is created immediately
 **And** My language preference is saved to my profile
 **And** I am logged in and redirected to the home page (Marketplace)
 
 **Given** I am a logged-in Buyer
 **When** I navigate to my Profile and click "Become a Seller"
 **Then** I enter the Seller Activation Workflow (FR-ACT-1)
 **And** I can provide my Shop Detals and Upload KYC
 
 **Given** I am a logged-in Buyer
 **When** I navigate to my Profile and click "Become a Courier"
 **Then** I enter the Courier Activation Workflow (FR-ACT-2)
 **And** I can provide my Vehicle Details and Upload KYC


### Story 1.3: Authentication & JWT Management

As a User,
I want to log in securely and stay authenticated across app restarts,
So that I don't have to enter my credentials every time.

**Acceptance Criteria:**

**Given** I have a registered account
**When** I log in with valid credentials
**Then** I receive a JWT Access and Refresh token pair
**And** The tokens are stored securely (HttpOnly cookie for Web, Capacitor secure storage for App)
**And** I can access protected routes
**When** My access token expires
**Then** The client automatically refreshes it using the refresh token

### Story 1.3b: Profile Settings & Language Persistence

As a User,
I want to change my language preference in my settings,
So that I can switch between French and English at any time.

**Acceptance Criteria:**

**Given** I am logged in
**When** I go to "Profile > Preferences"
**And** I toggle the Language switch (FR/EN)
**Then** The UI updates instantly without reloading the page overhead
**And** The preference is synced to my Backend Profile
**And** Future notifications are sent in this new language

### Story 1.4: Detailed Profile Activation Forms
 
 As a User activating a Pro role (Seller/Courier),
 I want to input my specific business or vehicle details,
 So that my profile is complete and ready for admin validation.
 
 **Acceptance Criteria:**
 
 **Given** I am in the "Become a Seller" flow
 **When** I fill in the Shop Name, Description, and Address
 **Then** A VendorProfile is created with status "PENDING_VALIDATION"
 
 **Given** I am in the "Become a Courier" flow
 **When** I select my Vehicle Type (Moto/Car/Van) and enter Plate Number
 **Then** A CourierProfile is created with status "PENDING_VALIDATION"


### Story 1.5: KYC Document Upload

As a Seller or Courier,
I want to upload a photo of my ID card,
So that I can verify my identity as required by the platform trust policy.

**Acceptance Criteria:**

**Given** I have a Vendor/Courier profile
**When** I upload a photo of my ID
**Then** The image is validated (format/size) and stored in a private S3 bucket (or local media in dev)
**And** My profile KYC status changes to "Under Review"
**And** I cannot perform active tasks (Sell/Deliver) yet

### Story 1.6: Admin Verification Workflow

As an Admin,
I want to review pending KYC documents and approve or reject them,
So that only verified actors operate on the platform.

**Acceptance Criteria:**

**Given** There are pending KYC submissions
**When** I view the Admin Dashboard
**Then** I see a list of users "Under Review" with their documents
**When** I click "Approve"
**Then** The user's status becomes "Verified" and they are notified
**When** I click "Reject"
**Then** I must provide a reason, and the user is notified to re-submit

## Epic 2: Marketplace Core & Logistics Setup

**Goal:** "En tant que vendeur, je peux établir mon catalogue et ma zone d'action. En tant qu'acheteur, je peux trouver des produits."

### Story 2.1: Product Catalog Management

As a Seller,
I want to create, edit, and delete products with photos and prices (CDF/USD),
So that I can build my digital store catalog.

**Acceptance Criteria:**

**Given** I am a verified Seller
**When** I create a new product
**Then** I can upload up to 5 photos
**And** I can set a price in either CDF or USD (system handles display conversion)
**And** The product is saved to the database
**And** I can view my list of created products

### Story 2.2: Product Availability & Stock Mode

As a Seller,
I want to easily toggle the availability of my products,
So that I don't receive orders for items I don't have in stock.

**Acceptance Criteria:**

**Given** I have an active product
**When** I toggle "Available" to OFF
**Then** The product is hidden from search results immediately
**And** No new orders can be placed for it
**When** I receive an order request
**Then** I must explicitly "Confirm Availability" before the order is finalized (Availability Check Model)

### Story 2.3: Offline-First Synchronization

As a Seller or Buyer on Mobile,
I want my app to work even when internet is spotty,
So that I can manage my store or view orders without interruption.

**Acceptance Criteria:**

**Given** I am using the mobile app
**When** I lose internet connection
**Then** I can still view previously loaded products and orders (cached in SQLite)
**And** I can make changes (create product, update status) which are queued locally
**When** Connection is restored
**Then** The queued changes are automatically synced to the backend via TanStack Query

### Story 2.4: Buyer Search & Filtering

As a Buyer,
I want to search for products by name and filter by category or price,
So that I can find exactly what I'm looking for.

**Acceptance Criteria:**

**Given** I am on the home screen
**When** I type "iPhone" in the search bar
**Then** I see a list of relevant results
**When** I apply a price filter "Under $500"
**Then** The list updates to show only matching items
**And** The search works fast (<200ms)

### Story 2.5: Geolocation & Distance Calculation

As a System (Backend),
I want to calculate distances between Buyers, Sellers, and Couriers,
So that we can enforce the 5km radius logic.

**Acceptance Criteria:**

**Given** A Buyer location (GPS lat/long) and a Seller location
**When** The Buyer searches for products
**Then** Only products from Sellers within 5km are shown (MVP Filter)
**And** The distance is displayed on the product card "2.3 km away"
**And** I can use PostGIS functions to query this efficiently

## Epic 3: Transaction Protocol & Double Handshake

**Goal:** "Nous pouvons exécuter une commande de bout en bout avec une preuve de passage de responsabilité physique sécurisée."

### Story 3.1: Order Creation & Workflow State Machine

As a Buyer,
I want to place an order that follows a strict lifecycle,
So that I know exactly what stage my purchase is in.

**Acceptance Criteria:**

**Given** I have found a product
**When** I click "Order"
**Then** An Order is created in state "PENDING_CONFIRMATION"
**When** The Seller confirms availability
**Then** The state moves to "CONFIRMED"
**When** A courier is assigned
**Then** The state moves to "ASSIGNED"
**And** The system supports states: PICKED_UP, IN_TRANSIT, DELIVERED, COMPLETED, CANCELLED

### Story 3.2: Courier Dispatch & Assignment

As a System,
I want to find the nearest available courier for a confirmed order,
So that the delivery process can start quickly.

**Acceptance Criteria:**

**Given** An order is "CONFIRMED"
**When** The dispatch algorithm runs
**Then** It identifies active couriers within 5km radius
**And** Sends a push notification to them "New Delivery Opportunity"
**When** A courier accepts
**Then** The order is assigned to them exclusively
**And** Other couriers can no longer accept it

### Story 3.3: Real-Time GPS Tracking

As a Buyer/Seller,
I want to see the courier's location on a map in real-time,
So that I can prepare for their arrival.

**Acceptance Criteria:**

**Given** An order is in progress (ASSIGNED/Active)
**When** The courier moves
**Then** Their phone sends GPS coordinates to the server via WebSocket
**And** My map updates instantly to show their new position
**And** The update frequency is battery-optimized (e.g., every 10s or 50m)

### Story 3.4: Double Handshake QR Scanner

As a Courier,
I want to scan QR codes at pickup and delivery,
So that I can prove I received the goods and delivered them safely.

**Acceptance Criteria:**

**Given** I am at the Seller's location
**When** I scan the Seller's "Handover QR Code"
**Then** The order state updates to "IN_TRANSIT" (Handshake 1)
**Given** I am at the Buyer's location
**When** The Buyer inspects the goods and shows their "Receiver QR Code"
**And** I scan it successfully
**Then** The order state updates to "DELIVERED" (Handshake 2)
**And** This action works offline and syncs when possible
**And** I receive immediate Haptic Feedback (Vibration) and a "Success Sound"
**And** The screen shows a full-screen Green Success Animation (Optimistic UI) before server confirmation

### Story 3.5: In-App Chat & Notifications

As a User,
I want to chat with the other party involved in my active order,
So that I can coordinate details like "I'm at the gate".

**Acceptance Criteria:**

**Given** I have an active order
**When** I open the chat view
**Then** I can send text messages to the relevant party (Buyer<->Seller or Buyer<->Courier)
**And** Messages are delivered in real-time via WebSocket
**When** I am outside the app
**Then** I receive a Push Notification for new messages
**And** The chat history is preserved for dispute resolution

## Epic 4: Fintech, Escrow & Floating Debt

**Goal:** "Mon argent est sécurisé pendant le trajet et je suis payé instantanément après la livraison sans risque."

### Story 4.1: Internal Ledger & Wallet System

As a System Architect,
I want to implement a double-entry ledger system,
So that we can track every single CDF/USD movement with zero error.

**Acceptance Criteria:**

**Given** The database is set up
**When** I create the Wallet and Transaction models
**Then** Every user gets a Wallet (multi-currency support)
**And** No fund modification is possible without a corresponding Transaction record (Audit trail)

### Story 4.2: Mobile Money Deposit Integration

As a Buyer,
I want to top up my Wallet or pay for an order using Mobile Money (M-Pesa/Airtel/Orange),
So that I can use digital funds on the platform.

**Acceptance Criteria:**

**Given** I am on the payment screen
**When** I choose "M-Pesa" and enter my phone number
**Then** A USSD push is triggered to my phone (Simulated)
**When** I approve the transaction
**Then** My internal Wallet is credited instantly
**And** The transaction is logged in the ledger

### Story 4.3: Order Escrow Logic

As a Buyer,
I want my funds to be held securely until I receive my product,
So that I am protected from scams.

**Acceptance Criteria:**

**Given** I have sufficient funds/wallet balance
**When** I confirm an order
**Then** The order amount is deducted from my "Available Balance" and moved to "Escrow Balance"
**And** The funds are NOT yet visible to the Seller
**And** The funds are locked and cannot be withdrawn

### Story 4.4: Floating Debt & Payout Mechanism

As a System,
I want to automatically distribute funds upon successful delivery,
So that Sellers and Couriers are paid instantly.

**Acceptance Criteria:**

**Given** An order is scanned as "DELIVERED"
**When** The Handshake 2 is validated
**Then** The funds move from Buyer's Escrow -> Seller's Available Wallet (Product Price)
**And** The funds move from Buyer's Escrow -> Courier's Available Wallet (Delivery Fee)
**And** The system takes its commission automatically
**And** Floating Debt (if applicable) is resolved

### Story 4.5: Withdrawal Request

As a Seller/Courier,
I want to withdraw my earnings to my Mobile Money account,
So that I can use my money in the real world.

**Acceptance Criteria:**

**Given** I have a positive "Available Balance"
**When** I request a withdrawal of 50,000 CDF
**Then** The system validates my balance
**And** Initiates a B2C transfer via Mobile Money API (Simulated)
**And** My Wallet is debited immediately

## Epic 5: Dashboards & System Visibility

**Goal:** "Je peux suivre mes gains, mes performances et gérer mes litiges."

### Story 5.1: Courier Dashboard & Performance

As a Courier,
I want to see my daily earnings and trust score,
So that I can track my performance and income.

**Acceptance Criteria:**

**Given** I am on the courier home screen
**Then** I see "Today's Earnings" widget
**And** I see a list of my completed trips
**And** I see my current "Trust Confidence Score" (Calculated based on successful deliveries)
**And** I see my current "Floating Debt" level (Cash collected - Commission)

### Story 5.2: Seller Business Dashboard

As a Seller,
I want a dashboard showing my sales and stock status,
So that I can manage my business efficiently.

**Acceptance Criteria:**

**Given** I am on the seller dashboard
**Then** I see a "Orders to Confirm" alert
**And** I see my "Total Sales" graph
**And** I see a breakdown of products by status (Available/Out of Stock)
**And** I can quickly navigate to my Product Catalog

### Story 5.3: Super Admin Analytics

As an Admin,
I want a global view of the platform's health,
So that I can detect issues or fraud patterns.

**Acceptance Criteria:**

**Given** I am logged in as Super Admin
**Then** I see the "Total Transaction Volume" (24h/7d/30d)
**And** I see the number of Active Users (Buyers/Sellers/Couriers)
**And** I see a list of "Flagged Transactions" or "Disputes" requiring intervention
**And** I can drill down into any specific Order ID to see its full audit trail
