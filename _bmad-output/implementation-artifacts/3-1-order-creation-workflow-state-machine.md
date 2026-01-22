# Story 3.1: Order Creation & Workflow State Machine

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a Buyer,
I want to place an order that follows a strict lifecycle,
so that I know exactly what stage my purchase is in.

## Acceptance Criteria

1. **Given** I have found a product
2. **When** I click "Order"
3. **Then** An Order is created in state "PENDING_CONFIRMATION"
4. **When** The Seller confirms availability
5. **Then** The state moves to "CONFIRMED"
6. **When** A courier is assigned
7. **Then** The state moves to "ASSIGNED"
8. **And** The system supports states: PICKED_UP, IN_TRANSIT, DELIVERED, COMPLETED, CANCELLED

## Tasks / Subtasks

- [ ] Backend: Order Module (`apps/api/modules/marketplace` or `logistics`? Decision: `marketplace`)
    - [ ] Create `Order` model
    - [ ] Fields: buyer (User), product (Product), status (Enum), total_amount, created_at, updated_at
    - [ ] Define Status Enum: `PENDING_CONFIRMATION`, `CONFIRMED`, `ASSIGNED`, `PICKED_UP`, `IN_TRANSIT`, `DELIVERED`, `COMPLETED`, `CANCELLED`
- [ ] Backend: Order API
    - [ ] `POST /api/v1/orders/` (Create)
    - [ ] `GET /api/v1/orders/` (List my orders)
    - [ ] `GET /api/v1/orders/{id}/` (Retrieve)
    - [ ] `PATCH /api/v1/orders/{id}/cancel/` (Cancel - with rules)
- [ ] Frontend: Order UI
    - [ ] `CheckoutPage.tsx` (Simple confirm button for now)
    - [ ] `OrderDetailPage.tsx` (Timeline view of states)
    - [ ] `OrderListPage.tsx`
- [ ] Backend: State Machine Logic
    - [ ] Use `django-fsm` or manual service methods `transition_to_xyz()` to enforce rules (e.g., can't go from CANCELLED to DELIVERED).

## Dev Notes

### Relevant Architecture Patterns
- **State Integrity**: "Rigid state machine... state transitions cryptographically or securely verified." For MVP, code-enforced transitions in `services.py` is sufficient.
- **Reference**: Architecture > "State Synchronization".

### Reference
- [Epic 3: Story 3.1](_bmad-output/planning-artifacts/epics.md#story-31-order-creation--workflow-state-machine)

## Dev Agent Record

### Agent Model Used
{{agent_model_name_version}}

### Completion Notes List
- [ ] Verified Order Creation
- [ ] Verified State Transitions prevented for invalid moves
