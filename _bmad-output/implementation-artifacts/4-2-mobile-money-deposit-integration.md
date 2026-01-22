# Story 4.2: Mobile Money Deposit Integration

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a Buyer,
I want to top up my Wallet or pay for an order using Mobile Money (M-Pesa/Airtel/Orange),
so that I can use digital funds on the platform.

## Acceptance Criteria

1. **Given** I am on the payment screen
2. **When** I choose "M-Pesa" and enter my phone number
3. **Then** A USSD push is triggered to my phone (Simulated)
4. **When** I approve the transaction
5. **Then** My internal Wallet is credited instantly
6. **And** The transaction is logged in the ledger

## Tasks / Subtasks

- [ ] Backend: Payment Gateway Interface (`apps/api/modules/finance`)
    - [ ] Create `PaymentGateway` interface (normalize different providers).
    - [ ] Implement `MockMobileMoneyProvider` (for Dev/MVP).
        - [ ] `initiate_payment(phone, amount)` -> Returns `transaction_ref`.
        - [ ] `check_status(transaction_ref)` -> Returns `SUCCESS/PENDING/FAILED`.
    - [ ] (Future) Integrate real APIs (MaxiCash, CinetPay, etc.).
- [ ] Backend: Deposit API
    - [ ] `POST /api/v1/finance/deposit/`
    - [ ] Payload: `{ amount, currency, provider: 'mpesa', phone_number }`
    - [ ] Logic: Call Gateway -> If Success (or Async Webhook) -> Credit Wallet via Ledger Service.
- [ ] Frontend: Top-Up UI
    - [ ] `WalletPage.tsx`: "Add Funds" button.
    - [ ] Modal: Select Provider -> Enter Phone -> Confirm.
    - [ ] Polling/Webhook listener for success state.

## Dev Notes

### Relevant Architecture Patterns
- **Abstraction**: Don't hardcode "M-Pesa". Use a Provider pattern so we can switch aggregators later.
- **Async Handling**: Real Mobile Money is async. The API receives a callback.
    - MVP: Determine if we simulate "Instant Success" or "Async Callback". **Decision: Instant Success for Dev simplicity, but architect the Webhook endpoint `POST /api/v1/finance/webhook/` now.**

### References
- [Epic 4: Story 4.2](_bmad-output/planning-artifacts/epics.md#story-42-mobile-money-deposit-integration)

## Dev Agent Record

### Agent Model Used
{{agent_model_name_version}}

### Completion Notes List
- [ ] Verified Mock Gateway credits wallet
- [ ] Verified Transaction Log correctness
