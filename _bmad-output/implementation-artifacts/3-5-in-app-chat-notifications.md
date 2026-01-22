# Story 3.5: In-App Chat & Notifications

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a User,
I want to chat with the other party involved in my active order,
so that I can coordinate details like "I'm at the gate".

## Acceptance Criteria

1. **Given** I have an active order
2. **When** I open the chat view
3. **Then** I can send text messages to the relevant party (Buyer<->Seller or Buyer<->Courier)
4. **And** Messages are delivered in real-time via WebSocket
5. **When** I am outside the app
6. **Then** I receive a Push Notification for new messages
7. **And** The chat history is preserved for dispute resolution

## Tasks / Subtasks

- [ ] Backend: Chat Module (`apps/api/modules/chat`)
    - [ ] Models: `ChatRoom` (linked to Order), `Message` (sender, content, timestamp)
    - [ ] API: `GET /api/v1/chat/{order_id}/messages/` (History)
    - [ ] WebSocket: `ChatConsumer` handling `chat.message` event
- [ ] Mobile: Push Notifications (`apps/web`)
    - [ ] Integrate Firebase Cloud Messaging (FCM) via `@capacitor/push-notifications`
    - [ ] Backend: Trigger FCM send on `Message.save()` signal if recipient not connected to WebSocket
- [ ] Frontend: Chat UI
    - [ ] `ChatPage.tsx`
    - [ ] UI: Bubble list (Right=Me, Left=Them)
    - [ ] Input field with Send button

## Dev Notes

### Relevant Architecture Patterns
- **Protocol**: Django Channels (WebSockets).
- **Persistence**: Store all messages in Postgres for "Dispute Resolution" (Audit capability).

### References
- [Epic 3: Story 3.5](_bmad-output/planning-artifacts/epics.md#story-35-in-app-chat--notifications)

## Dev Agent Record

### Agent Model Used
{{agent_model_name_version}}

### Completion Notes List
- [ ] Verified Real-time delivery
- [ ] Verified History persistence
