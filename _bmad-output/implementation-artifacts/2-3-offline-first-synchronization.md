# Story 2.3: Offline-First Synchronization

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a Seller or Buyer on Mobile,
I want my app to work even when internet is spotty,
so that I can manage my store or view orders without interruption.

## Acceptance Criteria

1. **Given** I am using the mobile app
2. **When** I lose internet connection
3. **Then** I can still view previously loaded products and orders (cached in SQLite)
4. **And** I can make changes (create product, update status) which are queued locally
5. **When** Connection is restored
6. **Then** The queued changes are automatically synced to the backend via TanStack Query

## Tasks / Subtasks

- [ ] Mobile: SQLite Integration (`apps/web`)
    - [ ] Install `@capacitor-community/sqlite`
    - [ ] Create `DatabaseService` to handle SQL connections
    - [ ] Define schemas for `Products` and `Orders` tables
- [ ] Mobile: Sync Engine
    - [ ] Implement `useSync` hook
    - [ ] Logic:
        1. On App Start (or specific triggers): Fetch latest from API -> Update SQLite
        2. On Offline Action: Write to SQLite + Add to `MutationQueue` table
        3. On Online Detection: Process `MutationQueue` -> Send to API
- [ ] Frontend: TanStack Query "Offline" Mode
    - [ ] Configure `QueryClient` with `persistQueryClient` (using SQLite adapter or similar) or build manual bridge
    - [ ] *Simpler MVP Approach*: Use `persistQueryClient` with `idb-keyval` (IndexedDB) for Web/PWA compatibility. SQLite is strictly better for complex queries but harder to set up. **Decision**: Use `TanStack Query Persister` with IndexedDB for Web/Android first. If performance issues arise, move to SQLite.
- [ ] Integration: Network Status
    - [ ] Use `@capacitor/network` to detect changes and trigger sync.

## Dev Notes

### Relevant Architecture Patterns
- **Architecture Decision**: "Offline-First Criticality". Architecture doc mentions "Robust local-first database on mobile (likely SQLite/Capacitor storage)".
- **Sync Strategy**: "Optimistic UI". Show the change as done immediately. If sync fails later, prompt user.

### References
- [Architecture: Offline Data](_bmad-output/planning-artifacts/architecture.md#data-architecture)
- [Epic 2: Story 2.3](_bmad-output/planning-artifacts/epics.md#story-23-offline-first-synchronization)

## Dev Agent Record

### Agent Model Used
{{agent_model_name_version}}

### Completion Notes List
- [ ] Verified Data persistence after app restart (Offline)
- [ ] Verified Mutation Queue processing upon reconnection
