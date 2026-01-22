# Story 1.5: KYC Document Upload

Status: ready-for-dev

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a Seller or Courier,
I want to upload a photo of my ID card,
so that I can verify my identity as required by the platform trust policy.

## Acceptance Criteria

1. **Given** I have a Vendor/Courier profile
2. **When** I upload a photo of my ID
3. **Then** The image is validated (format/size) and stored in a private S3 bucket (or local media in dev)
4. **And** My profile KYC status changes to "Under Review"
5. **And** I cannot perform active tasks (Sell/Deliver) yet

## Tasks / Subtasks

- [ ] Backend: File Storage (`apps/api/config/settings.py`)
    - [ ] Configure `MEDIA_ROOT` and `MEDIA_URL` for local dev
    - [ ] (Future/Optional) Configure S3/MinIO backend for prod
- [ ] Backend: KYC Model enhancement
    - [ ] Add `id_document` field (ImageField) to `VendorProfile` and `CourierProfile`
    - [ ] Add `kyc_status` field (Default: `NOT_SUBMITTED`. Choices: `NOT_SUBMITTED`, `PENDING_REVIEW`, `VERIFIED`, `REJECTED`)
- [ ] Backend: Upload API
    - [ ] Endpoint `POST /api/v1/profiles/vendor/kyc/`
    - [ ] Endpoint `POST /api/v1/profiles/courier/kyc/`
    - [ ] Validation: Max size 5MB, Allowed types [jpg, png, webp]
    - [ ] Logic: Update `kyc_status` to `PENDING_REVIEW` on successful upload
- [ ] Frontend: File Upload Component
    - [ ] Create `ImageUpload.tsx` component (Dropzone or Click-to-upload)
    - [ ] Show preview of selected image
    - [ ] Show progress bar during upload (AXIOS `onUploadProgress`)
- [ ] Mobile/Capacitor: Camera Integration
    - [ ] Use `@capacitor/camera` to take photo or pick from gallery
    - [ ] Pass the file (Blob/File object) to the same upload API

## Dev Notes

### Relevant Architecture Patterns
- **API File Handling**: Django Rest Framework `MultiPartParser` and `FormParser` are required for file uploads.
- **Capacitor Camera**:
    ```typescript
    const image = await Camera.getPhoto({
      quality: 90,
      allowEditing: false,
      resultType: CameraResultType.Uri
    });
    // Convert Uri to Blob for upload
    ```
- **Security**: The `id_document` should technically be private. In Django local dev, it's public via static serve. For Production, ensure we use Signed URLs or a private backend view to serve these files (NFR-SEC-1 Integrity/Privacy). *For MVP, standard Django media serving is accepted.*

### References
- [Architecture: Mobile Specifics](_bmad-output/planning-artifacts/architecture.md#mobile-specifics-capacitor)
- [Epic 1: Story 1.5](_bmad-output/planning-artifacts/epics.md#story-15-kyc-document-upload)

## Dev Agent Record

### Agent Model Used
{{agent_model_name_version}}

### Completion Notes List
- [ ] Verified Image Upload from Web
- [ ] Verified Image Upload from Mobile Simulator (if avail)
- [ ] Verified Status transition to PENDING_REVIEW
