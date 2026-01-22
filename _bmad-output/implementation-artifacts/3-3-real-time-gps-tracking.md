# Story 3.3: Real-Time GPS Tracking

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a Buyer/Seller,
I want to see the courier's location on a map in real-time,
so that I can prepare for their arrival.

## Acceptance Criteria

1. **Given** An order is in progress (ASSIGNED/Active)
2. **When** The courier moves
3. **Then** Their phone sends GPS coordinates to the server via WebSocket
4. **And** My map updates instantly to show their new position
5. **And** The update frequency is battery-optimized (e.g., every 10s or 50m)

## Tasks / Subtasks

- [ ] Backend: WebSocket Consumer (`apps/api/modules/logistics` or `chat`)
    - [ ] Create `CourierLocationConsumer` (Django Channels)
    - [ ] Protocol: `{"type": "location_update", "order_id": ID, "lat": X, "lng": Y}`
    - [ ] Logic: Broadcast processing -> Forward to Group `order_{id}`
- [ ] Mobile: Background Geolocation (`apps/web`)
    - [ ] Configure `@capacitor-community/background-geolocation` or standard Geolocation watcher if foreground-only for MVP
    - [ ] Logic: Watch Position -> Throttle (10s) -> Send via WebSocket
- [ ] Frontend: Map Component
    - [ ] Create `TrackingMap.tsx` (using Leaflet or Google Maps - Leaflet free for MVP)
    - [ ] Subscribe to WebSocket `order_{id}`
    - [ ] Update Marker position smoothly

## Dev Notes

### Relevant Architecture Patterns
- **Protocol**: "Real-time: Django Channels... Courier Location Streaming".
- **Security**: NFR-SEC-1 "Refuse execution on rooted devices". (Optional for this story, but keep in mind for production).
- **Battery**: "NFR-EFF-2 Background GPS < 15% battery/hour". Use coarse location or distance filter (update only if moved > 50m).

### References
- [Epic 3: Story 3.3](_bmad-output/planning-artifacts/epics.md#story-33-real-time-gps-tracking)

## Dev Agent Record

### Agent Model Used
{{agent_model_name_version}}

### Completion Notes List
- [ ] Verified WebSocket Connection
- [ ] Verified Latency (Visual check)
