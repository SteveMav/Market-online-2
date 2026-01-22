# Story 4.1: Internal Ledger & Wallet System

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a System Architect,
I want to implement a double-entry ledger system,
so that we can track every single CDF/USD movement with zero error.

## Acceptance Criteria

1. **Given** The database is set up
2. **When** I create the Wallet and Transaction models
3. **Then** Every user gets a Wallet (multi-currency support)
4. **And** No fund modification is possible without a corresponding Transaction record (Audit trail)

## Tasks / Subtasks

- [ ] Backend: Finance Module (`apps/api/modules/finance`)
    - [ ] Create `Wallet` model (User OneToOne).
        - [ ] Fields: `balance_cdf`, `balance_usd` (Integers/Decimal), `escrow_cdf`, `escrow_usd`.
    - [ ] Create `Transaction` model (Immutable Ledger).
        - [ ] Fields: `wallet` (FK), `amount`, `currency`, `type` (DEPOSIT, WITHDRAWAL, ESCROW_LOCK, PAYMENT, COMMISSION), `reference` (Order ID/Payment ID), `created_at`.
- [ ] Backend: Ledger Service
    - [ ] Implement `AtomicTransactionService`
    - [ ] Method `transfer(from_wallet, to_wallet, amount, currency, reference)` wrapped in `transaction.atomic()`.
    - [ ] Method `lock_escrow(wallet, amount, currency)`
    - [ ] Method `release_escrow(from_wallet, to_wallet, amount)`
- [ ] Backend: Wallet API
    - [ ] `GET /api/v1/finance/wallet/` (View my balance and history)

## Dev Notes

### Relevant Architecture Patterns
- **Fintech Core**: "Double-entry ledger system... precise tracking."
- **Data Integrity**: NEVER update `wallet.balance` directly without creating a `Transaction` row. Use a Django Signal or Service method to enforce this.
- **Currency**: "Always transmitted as integer (cents) or strict decimal string". Store as `DecimalField(max_digits=19, decimal_places=4)` or `BigIntegerField` (cents). **Decision: DecimalField** for easier DB math, but treat strict.

### References
- [Epic 4: Story 4.1](_bmad-output/planning-artifacts/epics.md#story-41-internal-ledger--wallet-system)

## Dev Agent Record

### Agent Model Used
{{agent_model_name_version}}

### Completion Notes List
- [ ] Verified Atomic Transfer logic
- [ ] Verified Balance integrity checks
