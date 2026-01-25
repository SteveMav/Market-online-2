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
3. **Then** A standard "Buyer" (default) account is created
4. **And** An OTP is sent to my email (simulated in dev)
5. **When** I enter the correct OTP
6. **Then** My account status changes to "Active"

## Tasks / Subtasks

- [x] Backend: Custom User Model (`apps/api/modules/users`)
    - [x] Create `CustomUser` model inheriting from `AbstractUser`
    - [x] Add fields: `phone_number` (unique), `is_vendor` (bool, default=False), `is_courier` (bool, default=False), `is_verified`
    - [x] Configure `AUTH_USER_MODEL` in settings
- [x] Backend: Registration API (Refactored)
    - [x] Logic: Validate -> Cache (Redis) -> Send OTP (Step 1)
    - [x] Logic: Verify OTP -> Create User in DB (Step 2)
    - [x] Endpoint: `POST /api/v1/users/register/` (Step 1)
    - [x] Endpoint: `POST /api/v1/users/activation/` (Step 2)
- [x] Frontend: Auth Store & Types (`apps/web`)
    - [x] Define `User` interface in `types/auth.ts`
    - [x] Implement `useAuth` hook (or similar state) to handle registration flow
- [x] Frontend: Registration UI
    - [x] Create `RegisterPage.tsx`
    - [x] Form: Email, Phone, Password, Confirm Password (NO Role Selection)
    - [x] OTP Input Dialog/Screen
    - [x] Handle success/error states (loading spinners, error messages)
- [ ] Mobile/Capacitor Specifics
    - [ ] Ensure keyboard handling works on mobile (inputs visible)

## Dev Notes

### Relevant Architecture Patterns
- **User Model**: `modules.users.models.User`.
- **Naming**: Python `phone_number` <-> API `phoneNumber` (Handled by `djangorestframework-camel-case`).
- **Auth Strategy**: custom "Deferred Creation" flow or direct creation with "is_active=False".
    - *Decision*: User data is NOT inserted into DB until OTP is verified. Redis holds the temporary state. This prevents spam accounts in the `users` table.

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
- [x] Verified User model creation
- [x] Tested Registration API via Postman/Curl
- [x] Verified Frontend Form validation (including Confirm Password)
- [x] Confirmed OTP simulation works

### File List
- [NEW] [apps.py](file:///apps/api/modules/users/apps.py)
- [NEW] [models.py](file:///apps/api/modules/users/models.py)
- [NEW] [test_models.py](file:///apps/api/modules/users/tests/test_models.py)
- [NEW] [0001_initial.py](file:///apps/api/modules/users/migrations/0001_initial.py)
- [NEW] [pytest.ini](file:///apps/api/pytest.ini)
- [MODIFY] [settings.py](file:///apps/api/config/settings.py)
- [MODIFY] [urls.py](file:///apps/api/config/urls.py)
- [NEW] [serializers.py](file:///apps/api/modules/users/serializers.py)
- [NEW] [views.py](file:///apps/api/modules/users/views.py)
- [NEW] [email.py](file:///apps/api/modules/users/email.py)
- [NEW] [services.py](file:///apps/api/modules/users/services.py)
- [NEW] [activation.html](file:///apps/api/templates/email/activation.html)
- [NEW] [test_registration.py](file:///apps/api/modules/users/tests/test_registration.py)
- [NEW] [test_activation.py](file:///apps/api/modules/users/tests/test_activation.py)
- [NEW] [auth.ts](file:///apps/web/src/types/auth.ts)
- [NEW] [useAuth.ts](file:///apps/web/src/hooks/useAuth.ts)
- [NEW] [useAuth.test.tsx](file:///apps/web/src/hooks/__tests__/useAuth.test.tsx)
- [NEW] [RegisterForm.tsx](file:///apps/web/src/components/auth/RegisterForm.tsx)
- [NEW] [OTPDialog.tsx](file:///apps/web/src/components/auth/OTPDialog.tsx)
- [NEW] [page.tsx](file:///apps/web/src/app/auth/register/page.tsx)
- [NEW] [RegisterForm.test.tsx](file:///apps/web/src/components/auth/__tests__/RegisterForm.test.tsx)

