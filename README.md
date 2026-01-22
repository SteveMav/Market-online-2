# market-online-2

Monorepo for the Marketplace RDC platform.

## Structure

```
market-online-2/
├── apps/
│   ├── api/       # Django 6.0 Backend
│   └── web/       # Next.js 16 + Capacitor 7.x
├── packages/      # Shared configurations
├── compose.yaml   # Docker services
├── turbo.json     # Turborepo configuration
└── package.json   # Root package
```

## Getting Started

```bash
# Install dependencies
pnpm install

# Start development servers
pnpm dev
```

## Scripts

- `pnpm dev` - Start all development servers
- `pnpm build` - Build all packages
- `pnpm test` - Run all tests
- `pnpm lint` - Lint all packages
