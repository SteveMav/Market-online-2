# Test Architecture

## Overview
This repository uses **Playwright** for End-to-End (E2E) testing. The test suite is designed for scalability, reliability, and maintainability.

## Directory Structure
```
tests/
├── e2e/                      # Test specifications
├── support/                  # Core infrastructure
│   ├── fixtures/             # Test fixtures (data, mocks) & mergeTests
│   ├── helpers/              # Reusable utility functions
│   └── page-objects/         # Page Object Models
```

## Setup & configuration

1. **Install dependencies**:
   ```bash
   npm install
   ```

2. **Environment Configuration**:
   Copy `.env.example` to `.env` (or use the root `.env`) and ensure `TEST_ENV`, `BASE_URL`, and `API_URL` are set.
   ```bash
   # .env
   BASE_URL=http://localhost:3000
   API_URL=http://localhost:8000/api
   ```

## Running Tests

- **Run all E2E tests**:
  ```bash
  npx playwright test
  # or via npm script
  npm run test:e2e
  ```

- **Run in headed mode** (visible browser):
  ```bash
  npx playwright test --headed
  ```

- **Run specific test file**:
  ```bash
  npx playwright test tests/e2e/example.spec.ts
  ```

- **Run with UI mode** (great for debugging):
  ```bash
  npx playwright test --ui
  ```

## Key Patterns

### 1. Fixtures & Factories
We use Playwright's fixture system extended with Data Factories.
- **Fixtures** (`tests/support/fixtures/index.ts`): Provide isolated environments and utilities for each test.
- **Factories** (`tests/support/fixtures/factories/`): Generate test data (users, products) and handle cleanup automatically.

### 2. Selectors
Prefer `data-testid` attributes over CSS classes or text selectors.
- Good: `page.locator('[data-testid="submit-btn"]')`
- Bad: `page.locator('.btn-primary')`

### 3. Failure Artifacts
Screenshots and videos are captured **only on failure** to save resources while aiding debugging.
