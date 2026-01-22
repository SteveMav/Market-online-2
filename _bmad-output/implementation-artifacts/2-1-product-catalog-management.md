# Story 2.1: Product Catalog Management

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a Seller,
I want to create, edit, and delete products with photos and prices (CDF/USD),
so that I can build my digital store catalog.

## Acceptance Criteria

1. **Given** I am a verified Seller
2. **When** I create a new product
3. **Then** I can upload up to 5 photos
4. **And** I can set a price in either CDF or USD (system handles display conversion)
5. **And** The product is saved to the database
6. **And** I can view my list of created products

## Tasks / Subtasks

- [ ] Backend: Marketplace Module (`apps/api/modules/marketplace`)
    - [ ] Create `Product` model (Foreign Key: VendorProfile)
    - [ ] Create `ProductImage` model (OneToMany with Product)
    - [ ] Fields: title, description, price_amount, price_currency (CDF/USD), stock_status (AVAILABLE/OUT_OF_STOCK)
    - [ ] Serializers: `ProductSerializer`, `ProductListSerializer`
- [ ] Backend: Product CRUD API
    - [ ] ViewSet `ProductViewSet` (List, Retrieve, Create, Update, Destroy)
    - [ ] Permission: `IsVendorOwner` (Can only edit own products)
    - [ ] Pagination support
- [ ] Frontend: Product Management UI
    - [ ] `ProductListPage.tsx` (Table/Grid of own products)
    - [ ] `ProductFormPage.tsx` (Add/Edit)
    - [ ] Validations: Price > 0, Title Required
- [ ] Frontend: Multi-Currency Input
    - [ ] Input component handling Currency selection (CDF/USD) + Amount
    - [ ] *Optimization*: Store as cents/smallest unit in DB, but simple decimal handling for MVP is acceptable if strictly validated. Architecture rule says "Integer cents preferred".

## Dev Notes

### Relevant Architecture Patterns
- **Module Boundary**: All marketplace logic stays in `apps/api/modules/marketplace`.
- **Naming**: `Product` vs `Item`. Use **Product**.
- **Currency Handling**:
    - DB: `price_amount` (Decimal or BigInt), `price_currency` (CharField: 'CDF', 'USD').
    - Frontend: Display formatted price e.g., "5000 FC" or "$2.50".
- **Image Handling**: Reuse the upload logic from Story 1.5 but allow multiple images.

### References
- [Architecture: Data Exchange](_bmad-output/planning-artifacts/architecture.md#format-patterns) (Currency rules)
- [Epic 2: Story 2.1](_bmad-output/planning-artifacts/epics.md#story-21-product-catalog-management)

## Dev Agent Record

### Agent Model Used
{{agent_model_name_version}}

### Completion Notes List
- [ ] Verified Product Creation with Images
- [ ] Verified List View shows only own products
- [ ] Verified Currency persistence
