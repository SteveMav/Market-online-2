# Story 4.4: Floating Debt & Payout Mechanism

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a System,
I want to automatically distribute funds upon successful delivery,
so that Sellers and Couriers are paid instantly.

## Acceptance Criteria

1. **Given** An order is scanned as "DELIVERED"
2. **When** The Handshake 2 is validated
3. **Then** The funds move from Buyer's Escrow -> Seller's Available Wallet (Product Price)
4. **And** The funds move from Buyer's Escrow -> Courier's Available Wallet (Delivery Fee)
5. **And** The system takes its commission automatically
6. **And** Floating Debt (if applicable) is resolved

## Tasks / Subtasks

- [ ] Backend: Payout Logic (`apps/api/modules/finance`)
    - [ ] `EscrowService.distribute_funds(order)`
    - [ ] Logic:
        - Unlock Buyer Escrow (`escrow -= total`).
        - Calculate Commission (e.g. 5% platform, 5% courier, 90% seller - *Define Logic*).
        - Transfer:
            - `Seller Wallet += Product Price - Commission`
            - `Courier Wallet += Delivery Fee - Commission`
            - `Platform Wallet += Commissions`
        - Log all as Transactions in one Atomic block.
- [ ] Backend: Integration with Logistics
    - [ ] Call `distribute_funds` automatically when Order State transitions to `DELIVERED`.

## Dev Notes

### Relevant Architecture Patterns
- **Floating Debt**: The PRD mentions "Floating Debt" (Platform covers stock cost during transit).
    - *Complexity*: If Order is Cash-on-Delivery (not MVP focus but mentioned), Courier carries debt.
    - *MVP Focus*: Focus on Digital Escrow Payout first. Floating debt logic is mostly relevant if Courier pays Seller in Cash at Pickup (Hybrid Model).
    - **Decision**: Implement standard Escrow Release first. If logic requires "Courier paying Seller at pickup", that's a different flow. **Stick to Digital Escrow for Stories 4.3/4.4.**

### References
- [Epic 4: Story 4.4](_bmad-output/planning-artifacts/epics.md#story-44-floating-debt--payout-mechanism)

## Dev Agent Record

### Agent Model Used
{{agent_model_name_version}}

### Completion Notes List
- [ ] Verified Atomic Distribution logic
- [ ] Verified Commission calculation
