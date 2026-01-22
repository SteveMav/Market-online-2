# Story 4.3: Order Escrow Logic

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a Buyer,
I want my funds to be held securely until I receive my product,
so that I am protected from scams.

## Acceptance Criteria

1. **Given** I have sufficient funds/wallet balance
2. **When** I confirm an order
3. **Then** The order amount is deducted from my "Available Balance" and moved to "Escrow Balance"
4. **And** The funds are NOT yet visible to the Seller
5. **And** The funds are locked and cannot be withdrawn

## Tasks / Subtasks

- [ ] Backend: Escrow Service (`apps/api/modules/finance`)
    - [ ] `EscrowService.lock_funds(order)`
    - [ ] Logic:
        - Check `buyer.wallet.balance >= order.total`
        - Atomic: `balance -= total`, `escrow += total`.
        - Create Transaction `type=ESCROW_LOCK`.
- [ ] Backend: Integration with Order Flow
    - [ ] Update `OrderService`: When Order moves to `CONFIRMED` (or earlier at creation? PRD says "When I confirm an order" -> implies creation + payment).
    - [ ] **Workflow**: Order Created (Pending Payment) -> Payment (Lock Escrow) -> Payment Confirmed -> Order Ready for Seller.
- [ ] Frontend: Checkout Payment
    - [ ] Buttons: "Pay from Wallet" vs "Pay via Mobile Money" (which deposits then pays).

## Dev Notes

### Relevant Architecture Patterns
- **State Machine Integration**: The Finance state (`ESCROW_LOCKED`) must sync with Order State (`CONFIRMED`).
    - If locking fails (insufficient funds), Order logic must handle it (Show error, stay in `PENDING_PAYMENT`).

### References
- [Epic 4: Story 4.3](_bmad-output/planning-artifacts/epics.md#story-43-order-escrow-logic)

## Dev Agent Record

### Agent Model Used
{{agent_model_name_version}}

### Completion Notes List
- [ ] Verified Funds locking
- [ ] Verified Order blocking on insufficient funds
