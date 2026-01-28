---
stepsCompleted: ['step-01-init', 'step-02-discovery', 'step-03-core-experience', 'step-04-emotional-response', 'step-05-inspiration', 'step-06-design-system', 'step-07-defining-experience', 'step-08-visual-foundation', 'step-09-design-directions', 'step-10-user-journeys', 'step-11-component-strategy', 'step-12-ux-patterns', 'step-13-responsive-accessibility', 'step-14-complete']
inputDocuments: [
  '_bmad-output/planning-artifacts/prd.md',
  '_bmad-output/project-context.md',
  '_bmad-output/implementation-artifacts/1-2-user-registration-otp.md',
  '_bmad-output/implementation-artifacts/1-4-role-based-profiles.md'
]
---

# UX Design Specification market online 2

**Author:** Steve
**Date:** 2026-01-27

---

<!-- UX design content will be appended sequentially through collaborative workflow steps -->

## Executive Summary

### Project Vision
Un écosystème de "Confiance & Logistique" pour Kinshasa, digitalisant le commerce informel via un modèle unique de "Double Handshake" (QR Code) et de "Dette Flottante". Le but est de sécuriser totalement les transactions (biens et fonds) pour éliminer la peur de l'arnaque.

### Target Users
1.  **Acheteurs (Sarah) :** Cherchent la sécurité et la commodité. Veulent acheter sans peur.
2.  **Vendeurs (Moussa) :** Veulent vendre plus large sans gérer une logistique complexe.
3.  **Livreurs (Junior) :** Cherchent des revenus flexibles sans capital de départ. Interface "Moto-friendly".

### Key Design Challenges
*   **Confiance Visuelle :** L'interface doit inspirer une confiance absolue (premium, pro) pour contrer la peur des arnaques.
*   **Contrainte "Offline-First" :** Le design doit gérer les états de chargement, les erreurs réseau et le fonctionnement hors ligne de manière gracieuse.
*   **Simplicité du "Handshake" :** Le processus de scan QR (pivot du système) doit être instantané et évident, même pour un utilisateur novice.

### Design Opportunities
*   **Identité "Premium" :** Utiliser des codes visuels modernes (Glassmorphism, Dark Mode soigné) pour élever la perception de valeur.
*   **Feedback Haptique & Visuel :** Animations de succès (micro-interactions) lors des scans QR pour renforcer le sentiment de sécurité instantanée.

## Core User Experience

### Defining Experience
L'expérience centrale est le **"Trust Handshake"**. Chaque interaction doit renforcer le sentiment de sécurité. L'acte de scanner un QR Code n'est pas technique, c'est un acte contractuel digitalisé. L'interface doit le traiter avec la solennité et la rapidité d'une poignée de main physique.

### Platform Strategy
*   **Mobile First (Terrain) :** Priorité absolue à l'app Livreur/Acheteur. Design contrasté pour visibilité extérieur (soleil). Gros boutons pour usage ganté/rapide.
*   **Offline-Critical :** L'interface ne doit jamais bloquer une action critique (Scan) à cause du réseau. État "En attente de synchro" clair mais non bloquant.
*   **Web (Gestion) :** Dashboard desktop pour la supervision et les "Power Sellers".

### Effortless Interactions
1.  **Fast-Scan :** Accès à la caméra en < 1 seconde depuis l'ouverture de l'app.
2.  **Smart-Onboarding :** Inscription uniquement avec Téléphone + OTP. Profilage progressif.
3.  **Auto-Brightness :** (Idéalement) forcer la luminosité max lors de l'affichage du QR code pour faciliter le scan par l'autre partie.

### Critical Success Moments
*   **La Validation (Le "Ping") :** Feedback instantané (Son + Haptique + Visuel) lors d'un scan réussi. Doit être gratifiant et sans ambiguïté.
*   **Le Déblocage des Fonds :** Notification immédiate "Argent Disponible" pour le vendeur/livreur.

### Experience Principles
1.  **Trust is Earned Fast:** Chaque seconde d'attente crée du doute. Performance = Confiance.
2.  **Clarity over Beauty:** En situation de stress (livraison dans la rue), la lisibilité prime sur l'esthétique pure.
3.  **No Dead Ends:** L'utilisateur doit toujours savoir quoi faire, même sans internet.

## Desired Emotional Response

### Primary Emotional Goals
1.  **SÉCURITÉ ABSOLUE (Peace of Mind) :** L'utilisateur doit ressentir une protection totale. "Ici, je ne peux pas me faire arnaquer."
2.  **FIERTÉ PRO (Empowerment) :** Vendeurs et livreurs doivent se sentir équipés d'outils "Business Class", valorisant leur travail quotidien.
3.  **MODERNITÉ :** Le sentiment d'être à la pointe, utilisant une technologie qui tranche avec les méthodes informelles "brouillonnes".

### Emotional Journey Mapping
*   **Inscription :** *Simplicité Rassurante*. Pas de paperasse, juste l'essentiel.
*   **Transaction (Handshake) :** *Tension Positive*. L'acte solennel de transfert de responsabilite.
*   **Confirmation :** *Soulagement Immédiat (Relief)*. Le "Ouf, c'est bon" instantané après le scan.
*   **Consultation Solde :** *Satisfaction*. Voir le fruit de son travail clairement affiché.

### Micro-Emotions
*   **Peur du Vide (Offline) :** Remplacer l'écran blanc "Pas de réseau" par un mode "Sauvegarde locale active" qui rassure ("Vos données sont sauves, on synchro après").
*   **Validation Sociale :** Le son de succès du scan doit être audible par les alentours, validant publiquement que la transaction est légitime.

### Design Implications
*   **Sons & Haptique :** Design sonore sur-mesure pour les actions financières (bruit de pièces ? son "validé" ?).
*   **Mots Choisis :** Utiliser un vocabulaire affirmatif ("Fonds Sécurisés", "Transfert Réussi") plutôt que technique.
*   **Visuals :** Utiliser des boucliers, des cadenas, des coches vertes animées pour marteler visuellement la sécurité.

### Emotional Design Principles
1.  **No Ambiguity:** En cas de doute, l'utilisateur a peur. Le design doit être binaire : C'est fait ou ce n'est pas fait. Pas de "peut-être".
2.  **Celebrate Success:** Chaque vente, chaque livraison est une victoire. L'interface doit la célébrer (petits confettis discrets, animation de score).
3.  **Respect the Hustle:** L'interface ne doit jamais faire perdre de temps à un livreur qui travaille.

## UX Pattern Analysis & Inspiration

### Inspiring Products Analysis
*   **Revolut (Fintech) :** Référence pour la "Tangibilité de l'argent" et la sécurité visuelle.
*   **Uber (Logistique) :** Référence pour l'ergonomie "One-Thumb" et la clarté cartographique.
*   **WhatsApp (Accessibilité) :** Référence pour la résilience réseau et l'adoption de masse en Afrique.

### Transferable UX Patterns
1.  **Bottom Sheet Navigation :** Tout le contenu interactif arrive par le bas de l'écran (Zone du pouce).
2.  **Optimistic UI :** Les actions sont validées visuellement *avant* la réponse serveur (avec gestion d'erreur discrète) pour fluidifier l'usage hors-ligne.
3.  **Status Timelines :** Visualisation linéaire simple de l'état de la commande (inspiré de Domino's/Uber Eats) pour rassurer sur l'avancement.

### Anti-Patterns to Avoid
*   **Blocking Loaders :** Jamais d'écran figé sur un spinner. Toujours des "Skeletons" ou une navigation libre.
*   **Drip Pricing :** Ne jamais cacher les frais. Transparence totale dès la fiche produit.
*   **Hamburger Menus :** Bannis sur mobile. Utilisation d'une "Bottom Tab Bar" pour les sections principales.

### Design Inspiration Strategy
Créer un hybride **"Fintech x Logistics"**.
*   **Adopter :** La rigueur typographique des apps bancaires pour les chiffres (Prix, Solde).
*   **Adapter :** L'interface de chat de WhatsApp pour en faire le journal de bord de la transaction (Log des événements + Chat humain).

## Design System Foundation

### 1.1 Design System Choice
**Shadcn UI + Tailwind CSS + Lucide Icons.**
Une approche "Copy-Paste" plutôt qu'une librairie lourde, offrant un contrôle total sur le code des composants.

### Rationale for Selection
1.  **Lightweight:** Crucial pour les performances sur les réseaux mobiles 3G en RDC.
2.  **Dark Mode First:** Support natif via variables CSS, indispensable pour l'autonomie des batteries des livreurs.
3.  **Accessible:** Radix UI garantit que les composants sont utilisables par tous (focus management, clavier).
4.  **Professional Aesthetic:** Le style par défaut est sobre, moderne et "Trust-inducing", aligné avec nos objectifs émotionnels.

### Implementation Approach
*   **Typography:** Inter (Google Font) pour une lisibilité optimale sur écrans denses.
*   **Icons:** Lucide-react (cohérent, léger).
*   **Animation:** Framer Motion pour les micro-interactions de succès (Scan, Paiement).

### Customization Strategy "Field-Ready"
*   **Touch Optimizations:** Tous les éléments interactifs auront une `min-height: 48px` et des `padding` généreux.
*   **Semantic Colors:** Définition de palettes fonctionnelles :
    *   `--color-trust`: Pour tout ce qui est validé/sécurisé (Vert émeraude).
    *   `--color-caution`: Pour les états d'attente/dette (Ambre/Rouge).
*   **High Contrast:** S'assurer que les textes sur fond sombre sont parfaitement lisibles en plein soleil (Ratio contraste AAA).

## 2. Core User Experience (Mechanics Detail)

### 2.1 Defining Experience
**"Scan-to-Release"**. L'action physique de scanner le QR code est le déclencheur direct et irrévocable du mouvement de fonds. C'est la fusion de la preuve de livraison et du paiement.

### 2.2 User Mental Model
Nous remplaçons l'échange physique "Cash contre Colis" par "QR contre Colis + Argent".
Pour réussir, le système doit reproduire l'immédiateté du cash. Le vendeur ne doit pas avoir l'impression de faire crédit.

### Success Criteria
1.  **Immédiateté :** Feedback visuel < 500ms.
2.  **Clarté Financière :** L'écran de succès ne dit pas juste "Bravo", il dit "Vous avez gagné X Francs".
3.  **Bilateralité :** L'acheteur doit aussi recevoir une confirmation immédiate que sa dette est éteinte.

### 2.5 Experience Mechanics (The Flow)
1.  **Trigger :** Gros bouton d'action flottant (FAB) "Scanner / Recevoir" présent sur l'écran d'accueil en mode course.
2.  **Action :** Caméra plein écran. Réticule intelligent qui détecte les QR même en angle ou faible luminosité.
3.  **Feedback :**
    *   *Son :* "Ka-ching" (Caisse enregistreuse) ou "Ping Sûr" (Bruit métallique).
    *   *Visuel :* Écran vert plein avec Checkmark animé.
    *   *Info :* Montant crédité affiché en très gros.
4.  **Clôture :** Pas besoin de cliquer "OK". L'écran se ferme tout seul après 3s ou via "Tap anywhere". Back to business.

## Visual Design Foundation

### Color System
*   **Palette Trust (Primaire) :** Emerald Green (`#059669`). Évoque la stabilité, l'argent, la permission. Utilisé pour les boutons principaux et succès.
*   **Palette Obsidian (Fond) :** Slate-950 (`#020617`). Un noir bleuté profond pour le 'Dark Mode' par défaut. Économise la batterie OLED et fait ressortir les couleurs vives.
*   **Palette Alert (Secondaire) :** Amber-500 (`#f59e0b`). Pour les états d'attente et actions requises.
*   **Surface Treatement :** Utilisation intensive de la transparence (`bg-slate-900/50 backdrop-blur-md`) pour créer de la hiérarchie sans alourdir.

### Typography System
*   **Interface (Body/Button) :** `Inter` (Google Fonts). Parfaite pour l'UI, excellente lisibilité des chiffres (Tabular nums pour les montants financiers).
*   **Headings (H1/H2) :** `Outfit` (Google Fonts). Une géométrique moderne qui donne une identité "Tech/Fintech" distinctive.
*   **Scale :** Base 16px. H1 Mobile à 24px (font-bold). H2 à 20px (font-semibold).

### Spacing & Layout Foundation
*   **Base Unit :** 4px (Tailwind standard).
*   **Touch Targets :** Zone interactive minimale de 44x44px (ou h-12 dans Tailwind).
*   **Safe Areas :** Padding horizontal standard de `px-4` (16px) sur mobile, `px-6` sur tablette.
*   **Corner Radius :** `rounded-xl` (12px) pour les cartes et modales, donnant une sensation moderne et amicale.

### Accessibility Considerations
*   **High Contrast Mode :** Les textes gris sur fond noir doivent être au minimum `text-slate-400` pour passer le ratio AA.
*   **Focus Ring :** Un anneau de focus `ring-2 ring-emerald-500` visible pour la navigation clavier (Web) et l'accessibilité Android.

## Design Direction Decision

### Design Directions Explored
1.  **Cyber-Logistics :** Haut contraste, bordures néon. Très lisible mais peut-être trop "Gaming/Sci-Fi" pour inspirer une confiance financière traditionnelle.
2.  **Trust-Banking :** Codes des néobanques (Revolut/N26). Dégradés sombres, effet verre. Inspire la sécurité des fonds.
3.  **Human-Field :** Design utilitaire "Gros doigts". Priorité à la fonction physique.

### Chosen Direction
**Hybride : "Premium Utility"**
Une fusion de l'esthétique "Trust-Banking" (pour l'émotion) et de l'ergonomie "Human-Field" (pour la fonction).

### Design Rationale
L'application doit être perçue comme un outil financier sérieux (d'où le rejet du style "Cyber" trop ludique). Cependant, elle est utilisée dans des conditions hostiles (soleil, mouvement), ce qui disqualifie le design bancaire standard souvent trop fin/petit.
Nous gardons les **codes couleurs de luxe** (Emerald/Slate) mais les appliquons sur des **gabarits industriels** (Gros textes, cibles tactiles énormes).

### Implementation Approach
*   **Composants Shadcn :** Utilisation des variantes `secondary` et `outline` pour les actions non-critiques afin de ne pas saturer l'écran de couleurs.
*   **Dark Mode Forcé :** Pour l'instant, nous designons en Dark Mode par défaut (cohérence + économie batterie), avec un mode Light "High Contrast" pour le plein soleil extrême si nécessaire plus tard.

## User Journey Flows

### 1. The Invisible Onboarding (Simplicité)
Flux d'inscription sans mot de passe, conçu pour convertir un utilisateur curieux en utilisateur actif en moins de 45 secondes.
```mermaid
graph TD
    A[Splash Screen] -->|Language Select| A
    A -->|New User| B[Enter Phone]
    B -->|Auto-Format| B
    B --> C[Verify OTP]
    C -->|Auto-Submit| D{Profile Exists?}
    D -->|No| E[Role Selection]
    E --> F[Minimal Profile (Name)]
    F --> G[Dashboard]
    style G fill:#10B981,stroke:#047857,stroke-width:2px
```

### 2. The Trust Handshake (Sécurité)
Le coeur du système. Doit fonctionner sans réseau et donner un feedback viscéral de succès.
```mermaid
graph TD
    A[Livreur: Scan] -->|Camera| B[Client: QR Code]
    B --> C{Network Check}
    C -->|Online| D[Server Validation]
    C -->|Offline| E[Local Crypto Validation]
    D --> F[Success State]
    E --> F[Success State (Pending Sync)]
    F -->|Sound + Haptic| G[Unlock Funds]
    G --> H[Update Local Wallets]
    style F fill:#10B981,stroke:#047857,stroke-width:4px
```

### Journey Patterns
*   **Auto-Advance Inputs:** Les champs OTP et codes PIN valident automatiquement dès qu'ils sont remplis.
*   **Optimistic Success:** On affiche l'écran "Vert" dès la validation locale, sans attendre l'ACK du serveur (qui se fera en background).
*   **Role-Based Morphing:** L'interface change (couleurs/boutons) selon qu'on est en mode "Acheteur" (Passif) ou "Livreur" (Actif).

### 3. The Language Switch (Inclusivité)
*   **Context:** Kinshasa est multilingue. L'app doit s'adapter.
*   **Initial Choice:** Détection langue téléphone, mais Override possible dès le Splash Screen (Toggle FR/EN discret).
*   **Persistent Location:** Toujours accessible dans "Profil > Préférences".
*   **Mechanic:** Switch instantané (sans reload). Persistance locale immédiate.

## Component Strategy

### Design System Components (Shadcn Wrapped)
Nous n'utilisons pas les composants bruts, mais des wrappers `ui/` pré-configurés :
*   **Smart Inputs :** Inputs avec validation intégrée et labels flottants.
*   **Mobile Dialogs :** Sur Desktop = Modale, sur Mobile = Bottom Sheet (Drawer).
*   **Feedback Toasts :** Notifications non-intrusives en haut (Desktop) ou bas (Mobile).

### Custom Components (The "Special Sauce")

#### `BalanceCard.tsx`
Carte de solde bancaire avec effet "Glassmorphism" profond.
*   **Props :** `amount`, `currency`, `hideBalance` (bool).
*   **Visuel :** Gradient diagonal `from-emerald-900 to-black`. Bordure supérieure lumineuse (`border-t-emerald-500/50`).

#### `TrustScanner.tsx`
Composant caméra optimisé pour la détection rapide.
*   **Overlay :** SVG path clip-path pour assombrir tout sauf la zone de scan.
*   **Haptic :** Vibration directe via `navigator.vibrate` à la détection.

#### `ActionFab.tsx`
Bouton d'action flottant principal.
*   **Position :** Fixe en bas à droite (ou centre).
*   **Style :** Circulaire ou "Squircle", ombre portée forte (`shadow-emerald-500/20`).

### Component Implementation Strategy
1.  **Atomic Design :**
    *   `atoms/` : Text, Icon, Spinner.
    *   `molecules/` : InputField, UserAvatar.
    *   `organisms/` : LoginForm, ScannerView.
2.  **Strict Typing :** Tous les composants exportent leurs `interface Props`.
3.  **Storybook Driven :** (Optionnel) Développement des composants isolés avant l'intégration.

### Implementation Roadmap
1.  **Auth Pack :** InputOTP, Button (Primary/Ghost), Card.
2.  **Core Pack :** BalanceCard, ActionFab, BottomNav.
3.  **Scanner Pack :** TrustScanner, PermissionRequest.
4.  **Settings Pack:** LanguageSwitcher (Dropdown/Toggle), UserPreferences.

## UX Consistency Patterns

### Button Hierarchy
*   **Primary (ActionFab):** Le bouton "Flottant" ou "Pleine Largeur". Réservé à l'action principale de la page (ex: "SCANNER", "CONFIRMER"). Couleur `Emerald-600`.
*   **Secondary (Outline):** Pour les actions alternatives (ex: "Annuler", "Retour"). Bordure fine, fond transparent.
*   **Text Link:** Pour la navigation secondaire (ex: "Mot de passe oublié ?"). Souligné discret.

### Feedback Patterns
*   **Toast (Non-bloquant):** Information de succès temporaire ("Copié !"). Apparaît en bas.
*   **Dialog (Bloquant):** Erreurs critiques ou confirmations destructives ("Supprimer ce compte ?"). Fond sombre (dimmed).
*   **Optimistic UI:** L'interface réagit *avant* la confirmation serveur. Si la requête échoue, un Toast d'erreur apparaît rétroactivement.

### Form Patterns
*   **Label Visibility:** Labels toujours visibles (pas de placeholder comme label).
*   **Inline Validation:** Feedback immédiat (Bordure Rouge/Verte) à la sortie du champ (onBlur) ou après délai (debounce).
*   **Numeric Priority:** Tous les champs montants/téléphones forcent le clavier numérique.

### Navigation Patterns
*   **Bottom Navigation:** Navigation principale (Dashboard, Scan, Wallet, Profil).
*   **Sheet Navigation:** Les détails (ex: une commande spécifique) s'ouvrent dans une "Sheet" qui couvre 90% de l'écran, gardant le contexte visible en arrière-plan.

## Responsive Design & Accessibility

### Responsive Strategy
*   **Mobile-First & One-Handed:** Design conçu pour que 90% des interactions soient possibles avec le pouce, en tenant le téléphone d'une main (contexte Moto).
*   **Environment-Aware:** Le "Dark Mode" n'est pas juste un thème, c'est une mesure de conservation d'énergie pour les livreurs qui n'ont pas de chargeur toute la journée.

### Breakpoint Strategy
Utilisation des breakpoints standards TailwindCSS, mais avec une discipline stricte :
*   `< 768px` (Mobile) : Bottom Nav Bar. Modales = Bottom Sheets.
*   `>= 768px` (Tablet/Desktop) : Side Nav Bar. Modales = Dialogues centrés.

### Accessibility Strategy "Sunlight Compliant"
*   **Solar Contrast:** Le contraste est calibré pour être lisible en plein soleil équatorial (Ratio AAA pour les textes critiques).
*   **No-Hover dependency:** Aucune information critique ne doit être cachée derrière un survol (hover), car inexistant sur mobile.
*   **Haptic Reinforcement:** L'interface utilise la vibration pour confirmer les actions, aidant les utilisateurs dans des environnements bruyants ou vibrants (moto).

### Testing Strategy
*   **The "Parking Lot" Test:** Tester l'interface dehors, en plein soleil, pour valider les contrastes.
*   **The "Glove" Test:** Tester les zones tactiles avec des gants de moto (imprécision tactile).
*   **Network Throttling:** Tester systématiquement en mode "Slow 3G" pour valider les Skeletons et les états d'attente.

## 3. Suggest Next Steps

### Recommended Path
**Solution Architecture -> Refactor Stories.**
Maintenant que l'UX "Offline" et "Trust" est définie, l'architecture technique doit suivre (gestion des QR codes signés, synchro locale).
Ensuite, les stories existantes devront être enrichies avec ces spécifications précises.
