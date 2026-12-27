# Frontend setup

This project uses a Vite + React SPA because the frontend is an internal tool that mainly needs fast iteration, authenticated app flows, and a clean connection to the FastAPI backend. We do not need the extra server-rendering, SEO, or full-stack routing features that Next.js is optimized for.

## Init (from empty `frontend/`)

```bash
cd frontend
pnpm create vite . --template react-ts
pnpm install
pnpm add react-router-dom @supabase/supabase-js
pnpm add -D tailwindcss @tailwindcss/vite
```

Before running shadcn, connect Tailwind and add the `@/` import alias. Without these, `shadcn init` fails:

1. `vite.config.ts`: add `tailwindcss()` (from `@tailwindcss/vite`) to `plugins`, and `resolve: { tsconfigPaths: true }`.
2. `tsconfig.json` and `tsconfig.app.json`: add `"paths": { "@/*": ["./src/*"] }` to `compilerOptions`.
3. `src/index.css`: replace the contents with `@import "tailwindcss";`.

Then:

```bash
pnpm dlx shadcn@latest init   # choose Radix UI, then Nova
pnpm dlx shadcn@latest add button
```

## Run

```bash
cd frontend
pnpm install
pnpm dev
```

## Check

```bash
pnpm tsc -b
pnpm lint
```
