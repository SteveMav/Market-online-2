# Story 4.5: Withdrawal Request

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a Seller/Courier,
I want to withdraw my earnings to my Mobile Money account,
so that I can use my money in the real world.

## Acceptance Criteria

1. **Given** I have a positive "Available Balance"
2. **When** I request a withdrawal of 50,000 CDF
3. **Then** The system validates my balance
4. **And** Initiates a B2C transfer via Mobile Money API (Simulated)
5. **And** My Wallet is debited immediately

## Tasks / Subtasks

- [ ] Backend: Withdrawal API (`apps/api/modules/finance`)
    - [ ] `POST /api/v1/finance/withdraw/`
    - [ ] Logic:
        - Check Balance.
        - Create Transaction `type=WITHDRAWAL_LOCK` (Deduct from Available, Hold in temporary state or just deduct if simulating instant).
        - Call `PaymentGateway.disburse(phone, amount)`.
        - If Success: `type=WITHDRAWAL_COMPLETE`. If Fail: Refund/Reverse.
- [ ] Frontend: Withdrawal UI
    - [ ] `WalletPage.tsx`: "Withdraw" button.
    - [ ] Form: Amount + Phone Number.
    - [ ] History List update.

## Dev Notes

### Relevant Architecture Patterns
- **Reversals**: Handling failed B2C transfers is critical in real Fintech.
    - **Simplicity**: For Demo/Dev, assume API calls succeed. In real code, implement "Pending Withdrawal" state which only finalizes when webhook confirms success.

### References
- [Epic 4: Story 4.5](_bmad-output/planning-artifacts/epics.md#story-45-withdrawal-request)

## Dev Agent Record

### Agent Model Used
{{agent_model_name_version}}

### Completion Notes List
- [ ] Verified Withdrawal validation
- [ ] Verified Wallet Debit logic
