# Story 3.2: Courier Dispatch & Assignment

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a System,
I want to find the nearest available courier for a confirmed order,
so that the delivery process can start quickly.

## Acceptance Criteria

1. **Given** An order is "CONFIRMED"
2. **When** The dispatch algorithm runs
3. **Then** It identifies active couriers within 5km radius
4. **And** Sends a push notification to them "New Delivery Opportunity"
5. **When** A courier accepts
6. **Then** The order is assigned to them exclusively
7. **And** Other couriers can no longer accept it

## Tasks / Subtasks

- [ ] Backend: Dispatch Algorithm (`apps/api/modules/logistics`)
    - [ ] Service method `find_nearby_couriers(order_location, radius=5km)`
    - [ ] Query `CourierProfile` where `status='ACTIVE'` and `location` is within radius
- [ ] Backend: Assignment Logic
    - [ ] Endpoint `POST /api/v1/orders/{id}/accept/`
    - [ ] Concurrency Check: Use `select_for_update()` to ensure race-condition proof locking. Only first courier wins.
    - [ ] Update Order status to `ASSIGNED`
- [ ] Notification: Dispatch
    - [ ] Integrate Push Notification stub (console log) for "New Order Available"
- [ ] Frontend: Courier Job Feed (`apps/web`)
    - [ ] `CourierJobsPage.tsx`: List of "Available Orders" near me
    - [ ] "Accept" button triggering the API

## Dev Notes

### Relevant Architecture Patterns
- **Concurrency**: "Handling concurrent actions... to prevent race conditions."
    - **Implementation**:
      ```python
      with transaction.atomic():
          order = Order.objects.select_for_update().get(id=order_id)
          if order.courier:
              raise AlreadyAssignedError()
          order.courier = request.user.courier_profile
          order.status = 'ASSIGNED'
          order.save()
      ```
- **Real-time**: Ideally, new jobs should appear via WebSocket, but for MVP, "Pull-to-refresh" or short polling is acceptable if WebSockets complexity is too high for this specific story. *Decision: Polling (15s) for MVP Alpha.*

### References
- [Epic 3: Story 3.2](_bmad-output/planning-artifacts/epics.md#story-32-courier-dispatch--assignment)

## Dev Agent Record

### Agent Model Used
{{agent_model_name_version}}

### Completion Notes List
- [ ] Verified Geo-query finds couriers
- [ ] Verified Concurrency Lock prevents double-assignment
