# Story 1.3: Authentication & JWT Management

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a User,
I want to stay authenticated across app restarts using my secure tokens,
so that I don't have to verify my phone number every time I open the app.

## Acceptance Criteria

1. **Given** I have a registered account
2. **When** I log in with valid credentials
3. **Then** I receive a JWT Access and Refresh token pair
4. **And** The tokens are stored securely (HttpOnly cookie for Web, Capacitor secure storage for App)
5. **And** I can access protected routes
6. **When** My access token expires
7. **Then** The client automatically refreshes it using the refresh token

## Tasks / Subtasks

- [ ] Backend: Configure JWT (`apps/api/config/settings.py`)
    - [ ] Configure `SIMPLE_JWT` settings (Lifetime: 15m Access, 7d Refresh)
    - [ ] Enable `HttpOnly` Cookies configuration if applicable, or standard Bearer Token response
- [ ] Frontend: Auth Store Actions (`apps/web`)
    - [ ] Implement `logout()` method (clear tokens + redirect to Splash)
    - [ ] Implement `checkAuth()` method (validate token on startup)
    - [ ] Implement `refreshToken()` logic (Axios interceptor)
- [ ] Frontend: Secure Storage Strategy
    - [ ] Create `token-storage.ts` abstraction
    - [ ] Web: Use `js-cookie` or standard HttpOnly cookies (preferred)
    - [ ] Mobile: Use `@capacitor/preferences` (formerly Storage) or `@capacitor-community/secure-storage`
- [ ] Frontend: Protected Route Wrapper
    - [ ] Create `ProtectedRoute.tsx` component or HOC
    - [ ] Redirect to `/` (Splash) if no valid token exists/refresh fails

## Dev Notes

### Relevant Architecture Patterns
- **Auth Method**: JWT (JSON Web Tokens) via `djoser` + `djangorestframework-simplejwt`.
- **Token Storage**:
    - **Web Constraint**: Start with `localStorage` or `js-cookie` for MVP speed, but architecture prefers HttpOnly cookies for security. However, dealing with Mobile App + API often makes "Header-based Auth" easier than Cookies.
    - **Hybrid Decision**: Use **Bearer Header** authentication. Client stores token.
        - Web: `localStorage` (Acceptable for MVP/Alpha, move to HttpOnly cookie later if XSS risk is high).
        - Mobile: `@capacitor/preferences` (Native storage).
- **Axios Interceptor**: Critical for handling `401 Unauthorized`.
    ```typescript
    apiClient.interceptors.response.use(
      (response) => response,
      async (error) => {
        // Logic to refresh token if 401 and try original request again
      }
    );
    ```

### References
- [Architecture: Auth Strategy](_bmad-output/planning-artifacts/architecture.md#authentication--security)
- [Epic 1: Story 1.3](_bmad-output/planning-artifacts/epics.md#story-13-authentication--jwt-management)

## Dev Agent Record

### Agent Model Used
{{agent_model_name_version}}

### Completion Notes List
- [ ] Verified Login Endpoint returns tokens
- [ ] Verified Axios Interceptor refreshes silent token
- [ ] Verified Logout clears state
