# Story 2.2: Product Availability & Stock Mode

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a Seller,
I want to easily toggle the availability of my products,
so that I don't receive orders for items I don't have in stock.

## Acceptance Criteria

1. **Given** I have an active product
2. **When** I toggle "Available" to OFF
3. **Then** The product is hidden from search results immediately
4. **And** No new orders can be placed for it
5. **When** I receive an order request
6. **Then** I must explicitly "Confirm Availability" before the order is finalized (Availability Check Model)

## Tasks / Subtasks

- [ ] Backend: Availability Logic
    - [ ] Update `Product` model with `is_available` boolean (or use stock_status enum)
    - [ ] Order Workflow: Add `AvailabilityCheck` step (State: `PENDING_CONFIRMATION`)
    - [ ] Endpoint `POST /api/v1/orders/{id}/confirm-availability/`
- [ ] Frontend: Quick Toggle
    - [ ] Add Toggle Switch to `ProductListPage` (Optimistic Update via React Query)
- [ ] Frontend: Seller Dashboard Notifications
    - [ ] "Pending Confirmation" Widget showing orders needing availability check
    - [ ] Actions: "Confirm" / "Reject (Out of Stock)"

## Dev Notes

### Relevant Architecture Patterns
- **Optimistic Updates**: Since availability toggling is frequent, the UI should update immediately while the API request processes in background.
- **State Machine**: This story introduces the first step of the Order State Machine.
    - Order Created -> **PENDING_AVAILABILITY** -> (Seller Confirms) -> **CONFIRMED/PENDING_PAYMENT**.

### References
- [Epic 2: Story 2.2](_bmad-output/planning-artifacts/epics.md#story-22-product-availability--stock-mode)

## Dev Agent Record

### Agent Model Used
{{agent_model_name_version}}

### Completion Notes List
- [ ] Verified Toggle hides product from public API
- [ ] Verified Order State Machine handles "Pending Confirmation"
