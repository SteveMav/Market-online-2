# Story 1.2: Invisible Onboarding (Phone + OTP) & Language

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a User (Buyer/Seller/Courier),
I want to select my language and sign in using just my Phone Number and an OTP (Invisible Onboarding),
so that I can access the platform instantly without remembering a password.

## Acceptance Criteria

1. **Given** I am launching the app for the first time
2. **When** I see the Splash Screen
3. **Then** I am prompted to select my language (Français / English)
4. **And** The app saves this preference locally
5. **And** I am presented with a simple "Enter Phone Number" screen
6. **When** I submit my phone number
7. **Then** An OTP is sent via SMS (simulated in dev)
8. **When** I enter the correct OTP
9. **Then** If I am a new user, a Buyer account is created automatically (Invisible Onboarding)
10. **And** I am logged in immediately without needing a password

## Tasks / Subtasks

- [ ] Backend: User Model Refinement
    - [ ] Update `CustomUser` to allow `email` to be blank/optional
    - [ ] Ensure `phone_number` is the primary unique identifier
    - [ ] Configure `djoser` or auth backend to support Passwordless (OTP-only) login
- [ ] Backend: Auth API
    - [ ] Endpoint `POST /auth/otp/request/`: Accepts { phoneNumber } -> Sends OTP
    - [ ] Endpoint `POST /auth/otp/verify/`: Accepts { phoneNumber, code } -> Returns JWT Token
    - [ ] Logic: Auto-create user if phone doesn't exist during Verify step
- [ ] Frontend: Onboarding Flow (`apps/web`)
    - [ ] Create `SplashScreen.tsx` with Language Selector (Set Locale)
    - [ ] Create `PhoneInput.tsx` with country code handling (+243 default)
    - [ ] Create `OTPInput.tsx` (Auto-advance, Paste support)
    - [ ] Implement `useAuth.loginWithPhone(phone)` and `useAuth.verifyOtp(phone, code)`
    - [ ] Remove legacy Email/Password registration forms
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

