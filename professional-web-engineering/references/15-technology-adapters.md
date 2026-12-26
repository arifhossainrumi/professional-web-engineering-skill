# 15 · Select by installed stack
Sources [STACK] [NEXT] [REACT] [PG] [MONGO] [VERCEL] [CF] [SSDF]. These are inspection prompts. Check actual versions, lockfiles, runtime and current provider documentation before relying on product behavior.

| Detected stack | Decisions to make | Evidence |
|---|---|---|
| Static HTML or Vite | Public base path, asset hashing, deep links, demo integration isolation. Assume bundled variables are public. | Serve the production output, open a nested URL directly, inspect emitted files and network |
| Next.js App Router | Keep private fetches and checks on server. Limit client boundaries. Treat actions and handlers as reachable endpoints. Choose freshness per route, partition private data and revalidate after writes. Check runtime and caching against installed major. | Compare anonymous and authenticated HTML/data, navigate after mutation, check production build and server traces |
| React and TypeScript | Use discriminated states, derive values, validate untrusted data at runtime, keep effects for external synchronization. Use stable keys, check hydration and cleanup. | Race two updates, navigate away and back, typecheck and inspect browser warnings |
| CSS or Tailwind | Expose semantic tokens through the project's supported configuration. Preserve statically discoverable classes or use explicit maps. | Inspect built styles across variants, themes and scripts |
| PostgreSQL or Neon | Confirm isolation, transaction boundaries, pool mode, constraints, compatible migrations and recovery. Use exact currency semantics. | Check transaction races and plans on realistic fixtures |
| MongoDB or Mongoose | Model closely related atomic changes together. Use conditional writes and unique indexes. Evaluate transactions for cross-document invariants. Check validation on each write method. | Verify real index creation, duplicate and stale updates, restore and retry behavior |
| Redis-backed features | Define namespace, expiration, failure response, atomic operations and authoritative source. | Test unavailable cache, stale reads and tenant separation |
| Django | Separate public static files from private media, check debug mode, allowed hosts, CSRF and proxy boundaries. | Run manage.py check --deploy with isolated production-like settings, then verify real route, permission and cache behavior in fixtures |
| Vercel | Verify preview and production scopes, runtime limits, costs, build-time variables, domains, server assets and rollback availability for the account. | Check the exact preview revision, an uncached route, private response policy and restored app compatibility |
| Cloudflare | Distinguish static assets from Worker-generated responses, origin and edge policy. Keep private objects restricted. | Verify deployed headers on assets AND dynamic responses, cache behavior and direct route refresh |

For other stacks use the same questions: what runs where, which state is authoritative, what is exposed, how updates invalidate data, how the build is verified, and how service is restored. Do not convert a project to a preferred stack without a requirement.
