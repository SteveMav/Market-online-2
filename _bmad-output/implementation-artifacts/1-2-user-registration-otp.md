# Story 1.2: User Registration & OTP

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a User (Buyer/Seller/Courier),
I want to register with my Email and Phone number and verify it via OTP,
so that I can create a verified account on the platform.

## Acceptance Criteria

1. **Given** I am a guest on the registration page
2. **When** I submit my email and phone number
3. **Then** A "Pending" user account is created
4. **And** An OTP is sent to my email (simulated in dev)
5. **When** I enter the correct OTP
6. **Then** My account status changes to "Active" (for Buyers) or "Pending Profile" (for Sellers/Couriers)

## Tasks / Subtasks

- [ ] Backend: Custom User Model (`apps/api/modules/users`)
    - [ ] Create `CustomUser` model inheriting from `AbstractUser`
    - [ ] Add fields: `phone_number` (unique), `role` (Buyer/Seller/Courier), `is_verified`
    - [ ] Configure `AUTH_USER_MODEL` in settings
- [ ] Backend: Registration API
    - [ ] Implement Djoser or custom ViewSet for registration
    - [ ] Logic: Create user -> Generate OTP (Redis/Cache) -> Send simulated email (Console Backend)
    - [ ] Endpoint: `POST /api/v1/auth/users/` (Register)
    - [ ] Endpoint: `POST /api/v1/auth/users/activation/` (Verify OTP)
- [ ] Frontend: Auth Store & Types (`apps/web`)
    - [ ] Define `User` interface in `types/auth.ts`
    - [ ] Implement `useAuth` hook (or similar state) to handle registration flow
- [ ] Frontend: Registration UI
    - [ ] Create `RegisterPage.tsx`
    - [ ] Form: Email, Phone, Password, Role Selection
    - [ ] OTP Input Dialog/Screen
    - [ ] Error handling (e.g., "User already exists")
- [ ] Mobile/Capacitor Specifics
    - [ ] Ensure keyboard handling works on mobile (inputs visible)

## Dev Notes

### Relevant Architecture Patterns
- **User Model**: `modules.users.models.User`.
- **Naming**: Python `phone_number` <-> API `phoneNumber` (Handled by `djangorestframework-camel-case`).
- **Auth Strategy**: JWT via Djoser. The OTP flow might replace or augment standard Djoser activation.
    - *Decision*: Use Djoser's `activation` logic if possible, or override `ActivationView` to accept OTP instead of UID/Token link if that helps UX (Short code vs Long Link). **For Mobile/SMS simulation**, a short 6-digit code stored in Redis with 5-min expiry is standard.

### Technical Requirements
- **Simulated OTP**: In Development, print OTP to server console or return in API response (debug mode only) for easy testing.
- **Validation**: Phone number regex validation (International format or simplified local).

### References
- [Architecture: Auth Strategy](_bmad-output/planning-artifacts/architecture.md#authentication--security)
- [Epic 1 Scoping](_bmad-output/planning-artifacts/epics.md#epic-1-trust--identity-foundation)

## Dev Agent Record

### Agent Model Used
{{agent_model_name_version}}

### Completion Notes List
- [ ] Verified User model creation
- [ ] Tested Registration API via Postman/Curl
- [ ] Verified Frontend Form validation
- [ ] Confirmed OTP simulation works
