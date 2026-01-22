# Story 2.5: Geolocation & Distance Calculation

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a System (Backend),
I want to calculate distances between Buyers, Sellers, and Couriers,
so that we can enforce the 5km radius logic.

## Acceptance Criteria

1. **Given** A Buyer location (GPS lat/long) and a Seller location
2. **When** The Buyer searches for products
3. **Then** Only products from Sellers within 5km are shown (MVP Filter)
4. **And** The distance is displayed on the product card "2.3 km away"
5. **And** I can use PostGIS functions (or Haversine formula) to query this efficiently

## Tasks / Subtasks

- [ ] Backend: PostGIS Setup (`apps/api/modules/logistics`)
    - [ ] Install `postgis` extension in Postgres Docker
    - [ ] Update `VendorProfile` and `CourierProfile` with `location = PointField()`
    - [ ] *Fallback*: If PostGIS is too heavy/complex for simple VPS, use Float fields (`latitude`, `longitude`) and Haversine formula in Python/SQL. **Decision: Use simple logic first.**
- [ ] Backend: Distance Filter
    - [ ] Create `DistanceFilter` class
    - [ ] Annotate querysets with distance relative to User's location header
- [ ] Frontend: Location Capture
    - [ ] Ask for Geolocation permission on startup
    - [ ] Generic `useLocation` hook
    - [ ] Pass `X-User-Lat` and `X-User-Long` headers in API requests

## Dev Notes

### Relevant Architecture Patterns
- **Geolocation**: "Precise 'Pin-drop' location is mandatory".
- **Database**: The Architecture calls for "PostgreSQL". PostGIS is the standard for geo, but adds deployment complexity (special docker image).
    - **Recommendation**: Start with simple `lat`/`lon` columns and Python `geopy` or SQL math (`(point(a,b) <@> point(x,y))`) for MVP. Upgrade to PostGIS later if complex polygon zones needed.

### References
- [Epic 2: Story 2.5](_bmad-output/planning-artifacts/epics.md#story-25-geolocation--distance-calculation)

## Dev Agent Record

### Agent Model Used
{{agent_model_name_version}}

### Completion Notes List
- [ ] Verified Distance Calculation accuracy
- [ ] Verified API Header location passing
