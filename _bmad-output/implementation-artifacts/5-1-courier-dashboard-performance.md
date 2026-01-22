# Story 5.1: Courier Dashboard & Performance

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a Courier,
I want to see my daily earnings and trust score,
so that I can track my performance and income.

## Acceptance Criteria

1. **Given** I am on the courier home screen
2. **Then** I see "Today's Earnings" widget
3. **And** I see a list of my completed trips
4. **And** I see my current "Trust Confidence Score" (Calculated based on successful deliveries)
5. **And** I see my current "Floating Debt" level (Cash collected - Commission)

## Tasks / Subtasks

- [ ] Backend: Courier Stats API (`apps/api/modules/logistics`)
    - [ ] `GET /api/v1/courier/stats/`
    - [ ] Logic:
        - Sum `amount` from `Transactions` of type `PAYMENT` where `date=today`.
        - Calculate Trust Score (Formula: `completed_trips / (total_assigned) * 100`).
        - Aggregate Debt (if using Hybrid mode, otherwise 0 for digital MVP).
- [ ] Frontend: Courier Dashboard (`apps/web`)
    - [ ] `CourierDashboardPage.tsx`
    - [ ] Stats Cards Component (Earnings, Trust, Debt)
    - [ ] Trip History List

## Dev Notes

### Relevant Architecture Patterns
- **Performance**: These stats can be heavy to calculate on the fly.
    - **Optimization**: For MVP, calculating on the fly is fine. For scale, use a Celery task to pre-calculate daily stats into a `CourierStats` model. *Decision: On-the-fly request is fine for MVP.*

### References
- [Epic 5: Story 5.1](_bmad-output/planning-artifacts/epics.md#story-51-courier-dashboard--performance)

## Dev Agent Record

### Agent Model Used
{{agent_model_name_version}}

### Completion Notes List
- [ ] Verified Earnings calculation matches Ledger
- [ ] Verified History list accuracy
