# Story 1.4: Role-Based Profiles

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a Seller or Courier,
I want to complete my specific profile information,
so that I can operate on the platform with the correct permissions.

## Acceptance Criteria

1. **Given** I am a logged-in user with no specific profile
2. **When** I select "Become a Seller"
3. **Then** I can fill in my Shop Name and Description
4. **And** A VendorProfile is linked to my User account
5. **When** I select "Become a Courier"
6. **Then** I can fill in my Vehicle Type and Plate Number
7. **And** A CourierProfile is linked to my User account

## Tasks / Subtasks

- [ ] Backend: Profile Models (`apps/api/modules/users` or separate modules)
    - [ ] Create `VendorProfile` model (user=OneToOne, shop_name, description, status)
    - [ ] Create `CourierProfile` model (user=OneToOne, vehicle_type, plate_number, status)
    - [ ] Run migrations
- [ ] Backend: Profile Request APIs (User Upgrade)
    - [ ] Endpoint `POST /api/v1/users/vendor-request/` (Creates VendorProfile with status=PENDING)
    - [ ] Endpoint `POST /api/v1/users/courier-request/` (Creates CourierProfile with status=PENDING)
    - [ ] Logic: Ensure `request.user` is used to link the profile automatically
    - [ ] Logic: Update user flags (`is_vendor`, `is_courier` - optionally, or rely on profile existence)
    - [ ] Permission: IsAuthenticated
- [ ] Frontend: Role Onboarding Views
    - [ ] Create `BecomeSellerPage.tsx` (Protected Route)
    - [ ] Create `BecomeCourierPage.tsx` (Protected Route)
    - [ ] Form validation (Shop Name required, Plate Number required if vehicle > bicycle)
- [ ] Frontend: Profile Context/State Update
    - [ ] Update `useAuth` to fetch and store the user's active profiles (`user.vendor_profile`, `user.courier_profile`)
    - [ ] UI conditional rendering: Show "Seller Dashboard" link only if `vendor_profile` exists.

## Dev Notes

### Relevant Architecture Patterns
- **Database Schema**:
    - `users_customuser` (Base Identity)
    - `marketplace_vendorprofile` (Seller Role - *Decision:* Place in `modules/marketplace` linked OneToOne to `AUTH_USER_MODEL`.)
    - `logistics_courierprofile` (Courier Role - *Decision:* Place in `modules/logistics` linked OneToOne to `AUTH_USER_MODEL`.)
- **Permissions**:
    - Custom permissions `IsVendor` and `IsCourier` will be needed for future stories. Implement them now adjacent to the profiles.

### Technical Requirements
- **Status Field**: Profiles should have a status: `PENDING`, `VERIFIED`, `REJECTED`, `SUSPENDED`. Start with `PENDING` default.

### References
- [Architecture: Module Definitions](_bmad-output/planning-artifacts/architecture.md#complete-project-directory-structure)
- [Epic 1: Story 1.4](_bmad-output/planning-artifacts/epics.md#story-14-role-based-profiles)

## Dev Agent Record

### Agent Model Used
{{agent_model_name_version}}

### Completion Notes List
- [ ] Verified VendorProfile creation
- [ ] Verified CourierProfile creation
- [ ] Verified Frontend correctly detects roles
