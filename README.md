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
npm install

# Start development servers
npm run dev
```

## Scripts

- `npm run dev` - Start all development servers
- `npm run build` - Build all packages
- `npm test` - Run all tests
- `npm run lint` - Lint all packages
