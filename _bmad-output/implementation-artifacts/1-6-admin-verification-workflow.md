# Story 1.6: Admin Verification Workflow

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As an Admin,
I want to review pending KYC documents and approve or reject them,
so that only verified actors operate on the platform.

## Acceptance Criteria

1. **Given** There are pending KYC submissions
2. **When** I view the Admin Dashboard
3. **Then** I see a list of users "Under Review" with their documents
4. **When** I click "Approve"
5. **Then** The user's status becomes "Verified" and they are notified
6. **When** I click "Reject"
7. **Then** I must provide a reason, and the user is notified to re-submit

## Tasks / Subtasks

- [ ] Backend: Admin API (`apps/api/modules/users`)
    - [ ] Endpoint `GET /api/v1/admin/kyc-pending/` (List all pending profiles)
    - [ ] Endpoint `POST /api/v1/admin/kyc-action/` (Approve/Reject)
        - [ ] Payload: `{ profile_id, type: 'vendor'|'courier', action: 'approve'|'reject', reason?: string }`
        - [ ] Logic: Update `kyc_status`, Send Email/Push Notification (Simulated)
    - [ ] Permission: `IsAdminUser` (Django staff)
- [ ] Frontend: Admin Dashboard (`apps/web`)
    - [ ] Create `AdminLayout` (Sidebar, Navbar)
    - [ ] Create `KYCReviewPage.tsx`
    - [ ] List Component: DataTable with "View Document" button
    - [ ] Modal: Review Document (Show Image), Approve Button, Reject Button (with Textarea)
- [ ] Notification System Integration (Mock)
    - [ ] Create a `NotificationService` that simply logs to console for now (e.g. "Sending email to user@test.com: Your KYC is approved")

## Dev Notes

### Relevant Architecture Patterns
- **RBAC**: Admin users are `is_staff=True` in Django.
- **Frontend Admin**:
    - Build this into the *same* `apps/web` application but under `/admin` route.
    - Check user role/permissions in `AdminLayout`. If not admin, redirect to `/`.
    - *Alternative*: Use Django Admin?
        - **Decision**: The requirement implies a custom "Admin Dashboard" (FR-DASH-3) rather than the raw Django Admin interface. Django Admin is for superusers/developers. The "KYC Reviewer" might be a non-technical staff member. **Build a custom React view.**

### References
- [Epic 1: Story 1.6](_bmad-output/planning-artifacts/epics.md#story-16-admin-verification-workflow)
- [Architecture: Dashboard](_bmad-output/planning-artifacts/architecture.md#dashboard--analytics-fr-dash-1-2-3)

## Dev Agent Record

### Agent Model Used
{{agent_model_name_version}}

### Completion Notes List
- [ ] Verified Pending List fetch
- [ ] Verified Approve Action updates DB
- [ ] Verified Reject Action updates DB
