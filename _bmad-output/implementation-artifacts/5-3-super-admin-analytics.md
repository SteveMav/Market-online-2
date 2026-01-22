# Story 5.3: Super Admin Analytics

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As an Admin,
I want a global view of the platform's health,
so that I can detect issues or fraud patterns.

## Acceptance Criteria

1. **Given** I am logged in as Super Admin
2. **Then** I see the "Total Transaction Volume" (24h/7d/30d)
3. **And** I see the number of Active Users (Buyers/Sellers/Couriers)
4. **And** I see a list of "Flagged Transactions" or "Disputes" requiring intervention
5. **And** I can drill down into any specific Order ID to see its full audit trail

## Tasks / Subtasks

- [ ] Backend: Analytics API (`apps/api/modules/finance`)
    - [ ] `GET /api/v1/admin/analytics/`
    - [ ] Queries:
        - Volume: Sum transaction amounts grouped by date.
        - Users: Count Distinct Users active in last N days.
        - Disputes: Count open support tickets / flagged orders.
- [ ] Backend: Order Audit View
    - [ ] `GET /api/v1/admin/order/{id}/audit/` (Shows State transitions + Transaction logs + Chat logs).
- [ ] Frontend: Admin Analytics (`apps/web`)
    - [ ] Add to `AdminLayout`.
    - [ ] `AnalyticsPage.tsx`: Big Number Cards + Charts.

## Dev Notes

### Relevant Architecture Patterns
- **Data Privacy**: Admin view should expose data but respect internal policy (e.g., Don't show raw passwords/tokens).
- **Audit**: "Drill down into any specific Order ID to see its full audit trail". This implies fetching related `Transaction` and `OrderStateLog` (internal history) objects.

### References
- [Epic 5: Story 5.3](_bmad-output/planning-artifacts/epics.md#story-53-super-admin-analytics)

## Dev Agent Record

### Agent Model Used
{{agent_model_name_version}}

### Completion Notes List
- [ ] Verified Global Stats accuracy
- [ ] Verified Audit Trail completeness
