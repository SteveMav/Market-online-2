# Story 2.4: Buyer Search & Filtering

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a Buyer,
I want to search for products by name and filter by category or price,
so that I can find exactly what I'm looking for.

## Acceptance Criteria

1. **Given** I am on the home screen
2. **When** I type "iPhone" in the search bar
3. **Then** I see a list of relevant results
4. **When** I apply a price filter "Under $500"
5. **Then** The list updates to show only matching items
6. **And** The search works fast (<200ms)

## Tasks / Subtasks

- [ ] Backend: Search API (`apps/api/modules/marketplace`)
    - [ ] Add `django-filter` to `ProductViewSet`
    - [ ] Enable `SearchFilter` (fields: title, description)
    - [ ] Enable `OrderingFilter` (price, date)
    - [ ] Enable `DjangoFilterBackend` (price_min, price_max, category)
- [ ] Frontend: Search Implementation (`apps/web`)
    - [ ] Search Bar Component with Debounce (500ms)
    - [ ] Filter Sidebar/Modal (Price Range Slider, Category Checkboxes)
    - [ ] Update `ProductListPage` to accept query params (`?search=foo&min_price=10`)

## Dev Notes

### Relevant Architecture Patterns
- **Database**: Product search in MVP can use Postgres `icontains` or `SearchVector` (Full Text Search) for better results. **Recommend: `SearchVector` on title/description.**
- **Performance**: Ensure database indexes exist on filtered fields (`price_amount`, `title`).

### References
- [Epic 2: Story 2.4](_bmad-output/planning-artifacts/epics.md#story-24-buyer-search--filtering)

## Dev Agent Record

### Agent Model Used
{{agent_model_name_version}}

### Completion Notes List
- [ ] Verified Search returns correct results
- [ ] Verified Filters work in combination with search
