# Story 3.4: Double Handshake QR Scanner

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a Courier,
I want to scan QR codes at pickup and delivery,
so that I can prove I received the goods and delivered them safely.

## Acceptance Criteria

1. **Given** I am at the Seller's location
2. **When** I scan the Seller's "Handover QR Code"
3. **Then** The order state updates to "IN_TRANSIT" (Handshake 1)
4. **Given** I am at the Buyer's location
5. **When** The Buyer inspects the goods and shows their "Receiver QR Code"
6. **And** I scan it successfully
7. **Then** The order state updates to "DELIVERED" (Handshake 2)
8. **And** This action works offline and syncs when possible

## Tasks / Subtasks

- [ ] Backend: QR Generation (`apps/api/modules/logistics`)
    - [ ] Endpoint `GET /api/v1/orders/{id}/qr/pickup/` (For Seller)
    - [ ] Endpoint `GET /api/v1/orders/{id}/qr/delivery/` (For Buyer)
    - [ ] Secure Token logic: The QR should contain a signed JWT/Token that validates the specific action for that specific order.
- [ ] Backend: Scan Verification API
    - [ ] Endpoint `POST /api/v1/orders/{id}/scan/`
    - [ ] Payload: `token` (from QR)
    - [ ] Logic: Decode token, verify action (PICKUP vs DELIVERY), update State.
- [ ] Frontend: QR Display
    - [ ] `QRCodeView.tsx`: Use `react-qr-code` to render the token.
- [ ] Mobile: Scanner Component
    - [ ] `QRScanner.tsx`: Overlay using `@capacitor/camera` or `@capacitor-community/barcode-scanner`.
    - [ ] Handle "Scan Success" -> Call API.

## Dev Notes

### Relevant Architecture Patterns
- **Trust Protocol**: "Cryptographic chain of custody". The token in the QR code is the key.
- **Offline**: If offline, store the Scanned Token in SQLite/Queue. When online, POST it. The server verifies the token validity (timestamp/signature) even if delayed.

### References
- [Epic 3: Story 3.4](_bmad-output/planning-artifacts/epics.md#story-34-double-handshake-qr-scanner)

## Dev Agent Record

### Agent Model Used
{{agent_model_name_version}}

### Completion Notes List
- [ ] Verified Pickup Scan transitions state
- [ ] Verified Delivery Scan transitions state
