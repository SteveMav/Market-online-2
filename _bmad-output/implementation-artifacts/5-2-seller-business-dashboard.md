# Story 5.2: Seller Business Dashboard

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a Seller,
I want a dashboard showing my sales and stock status,
so that I can manage my business efficiently.

## Acceptance Criteria

1. **Given** I am on the seller dashboard
2. **Then** I see a "Orders to Confirm" alert
3. **And** I see my "Total Sales" graph
4. **And** I see a breakdown of products by status (Available/Out of Stock)
5. **And** I can quickly navigate to my Product Catalog

## Tasks / Subtasks

- [ ] Backend: Seller Stats API (`apps/api/modules/marketplace`)
    - [ ] `GET /api/v1/seller/stats/`
    - [ ] Logic:
        - `orders_pending`: Count of Orders in `PENDING_CONFIRMATION`.
        - `sales_today`: Sum of `CONFIRMED` orders (or `DELIVERED` for cash accuracy).
        - `stock_summary`: Count available vs unavailable products.
- [ ] Frontend: Seller Dashboard (`apps/web`)
    - [ ] `SellerDashboardPage.tsx`
    - [ ] Components: `AlertBanner` (Actionable Items), `SalesChart` (Recharts or similar), `InventorySummary`.

## Dev Notes

### Relevant Architecture Patterns
- **Frontend Libs**: Use `Recharts` for graphs if needed, or simple Tailwind stats cards for MVP to save bundle size. **Decision: Simple Cards first.**

### References
- [Epic 5: Story 5.2](_bmad-output/planning-artifacts/epics.md#story-52-seller-business-dashboard)

## Dev Agent Record

### Agent Model Used
{{agent_model_name_version}}

### Completion Notes List
- [ ] Verified Actionable Alerts
- [ ] Verified Sales aggregation accuracy
