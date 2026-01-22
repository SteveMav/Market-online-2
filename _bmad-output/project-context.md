---
project_name: 'market online 2'
user_name: 'Steve'
date: '2026-01-21'
sections_completed: ['technology_stack', 'critical_rules', 'usage_guidelines']
status: 'complete'
rule_count: 22
optimized_for_llm: true
existing_patterns_found: 0
---

# Project Context for AI Agents

_This file contains critical rules and patterns that AI agents must follow when implementing code in this project. Focus on unobvious details that agents might otherwise miss._

---

## Technology Stack & Versions

- **Backend Framework**: Django 6.0 (Python 3.12+)
- **Frontend Framework**: Next.js 16 (App Router, TypeScript 5.x)
- **Mobile Runtime**: Capacitor 7.x
- **Database**: PostgreSQL (via Docker)
- **Caching**: Redis (via Docker)
- **State Management**: TanStack Query (React Query) + SQLite (Mobile)
- **API Schema**: OpenAPI 3.0 via `drf-spectacular`

## Critical Implementation Rules

### Language-Specific Rules (The "Two Language" Problem)

- **Strict Boundary**: Python uses `snake_case`, TypeScript uses `camelCase`.
- **API Conversion**: Django must use `djangorestframework-camel-case` middleware. Frontend agents must NEVER manually map keys (e.g., `data.user_id`). Assume `data.userId` works.
- **Types**: Frontend must use `openapi-typescript` generated types. Never type `any` for API responses.

### Framework-Specific Rules

**Django 6.0:**
- **Business Logic**: Must reside in `modules/<domain>/services.py`, NOT in Views or Models.
- **Async**: Use `async def` for Views and Consumers. Django 6 has native async ORM - prefer it over `sync_to_async` wrappers where stable.

**Next.js 16 (App Router):**
- **Server vs Client**: Default to Server Components. Use `"use client"` ONLY when interactivity (hooks) is required.
- **Capacitor Compatibility**: Avoid Node.js-specific APIs (`fs`, `crypto`) in Client Components used by mobile. Check `if (Capacitor.isNativePlatform())` before web-only calls.

### Testing Rules

- **Backend**: `pytest` is the runner. Use `modules/<domain>/tests/` folder.
- **Frontend**: `vitest` + `react-testing-library`. Co-located `__tests__` folder.
- **Mobile**: Verification of "Offline Mode" requires mocking the Network Status hook, not just the API fetch.

### Code Quality & Style Rules

- **Linting**: Prettier + ESLint (Standard Config).
- **Naming**: 
    - React Components: `PascalCase.tsx`
    - API Routes: `route.ts` (Next.js standard)
    - Python Files: `snake_case.py`
- **Comments**: Docstrings are mandatory for all public Service methods.

### Development Workflow Rules

- **Monorepo**: Run commands from root via Turbo: `turbo dev` or `pnpm dev`.
- **Migrations**: Always run `python manage.py makemigrations` inside the specific module scope if possible, or audit the output to ensure no cross-module dependency bleed.

### Critical Don't-Miss Rules

- **Float for Money**: NEVER use `float` for currency calculation. Use `Decimal` (Python) or integer cents (JS).
- **Hardcoded URLs**: Never `localhost:8000`. Use `env.NEXT_PUBLIC_API_URL`.
- **Root Detection**: Courier App MUST check for root/jailbreak on startup.

---

## Usage Guidelines

**For AI Agents:**

- Read this file before implementing any code
- Follow ALL rules exactly as documented
- When in doubt, prefer the more restrictive option
- Update this file if new patterns emerge

**For Humans:**

- Keep this file lean and focused on agent needs
- Update when technology stack changes
- Review quarterly for outdated rules
- Remove rules that become obvious over time

Last Updated: 2026-01-21
