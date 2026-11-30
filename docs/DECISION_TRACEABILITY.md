# Decision traceability — 30 November 2026

Audit of the founder's technical standards conversation (including recovered earlier stack decisions) against the canonical rule IDs. This is a coverage review, not verification that any product already implements the controls. Preserve later corrections over earlier suggestions. The source conversation is not reproduced verbatim; recovered earlier details are based on available conversation records.

| Conversation topic / agreed outcome | Rules |
|---|---|
| Chief of Staff, founder authority, bounded work, independent review, scope, approval, persistent evidence | GOV-01, GOV-02, GOV-03, QA-04 |
| Default stack with justified alternatives; modular shared code and separation of concerns | ARC-01 |
| Next.js, strict TypeScript, Tailwind theme foundation; shadcn, MUI, Chakra, Mantine, Radix/Headless alternatives | ARC-02, DES-01 |
| Extend Next.js backend; REST versioning, compatibility, Swagger/OpenAPI, Zod, auth/authz | ARC-03 |
| React Native, Expo, Expo Router, TypeScript, NativeWind and React Native Paper | ARC-04 |
| Bun over pnpm, Turborepo, ESLint, Prettier, Storybook, Zod, lockfiles, Conventional Commits, SemVer | ARC-05, CIC-05 |
| English only, no i18n infrastructure | ARC-06 |
| Reusable account/profile, notification settings, admin and audit foundation | ARC-07 |
| Five approved palettes with exact colours, Graphite default, light/dark/system, persistence, central tokens | DES-01, DES-02 |
| Accessibility target, responsive and theme checks, design documentation | DES-03, DES-04, QA-03 |
| Supabase/PostgreSQL, native SQL only, no Drizzle, generated DB types, all Supabase files in one folder with instructions | DAT-01, DAT-02 |
| Supabase Auth, self-hostable SAML/SSO alternative Keycloak and Authentik | DAT-03 |
| Single/multi-tenant, organisation membership, invitations, RBAC and strict RLS | DAT-04 |
| Two remote Supabase projects dev/prod, synthetic seeds, optional local Docker or preview, no required third project | DAT-05, DAT-06, CIC-03 |
| Backward-compatible migrations, clean tests, rollback/forward fix, separate credentials and explicit targets | DAT-06, DAT-07 |
| GDPR, retention, secure deletion, encryption and access controls | DAT-08, SEC-01 |
| Managed-first Vercel/Render, limited AWS, optional Docker/Kubernetes self-deployment | INF-01, INF-03 |
| Cloudflare DNS/CDN/WAF, Terraform for applicable infrastructure | INF-02 |
| Redis caching/rate limits/locks, Upstash managed option, BullMQ persistent workers only, Vercel Cron/K8s CronJobs, durable PostgreSQL records | INF-04, INF-05 |
| Environment-first secrets, local .env, native managed secrets, Zod and OIDC | INF-06 |
| Kubernetes External Secrets Operator with HashiCorp Vault, least privilege and rotation | INF-07 |
| Supabase Storage, R2/S3 alternatives, Resend email | INT-01, INT-02 |
| Expo Push, Supabase Realtime in-app, preferences and tracking | INT-02 |
| Exclusive Cloudflare AI Gateway, Vercel AI SDK, model providers/local models through gateway, pgvector, MCP, Zod, limits and routing | INT-03, INT-04 |
| Stripe only, optional payment integration, subscriptions and other billing | INT-05 |
| OpenFeature, PostHog default, LaunchDarkly optional | INT-06 |
| Cloudflare Web Analytics marketing; PostHog products; Umami self-hosted; Amplitude/Mixpanel optional | INT-07 |
| GitHub Actions primary, GitLab alternative, shared templates and tests/scans/infra/builds/deploys | CIC-01 |
| GitHub Free private repo branch protection limitation; trunk-based, PR/MR by policy, Husky supplementary | CIC-02, CIC-04 |
| Dev deploy on merge, separate credentials and manual production promotion, rollback/versioning | CIC-03, CIC-04, CIC-05 |
| Expo EAS, TestFlight/Google Play, OTA preferred, channels/runtime/native rebuilds, staged rollout | CIC-06 |
| Semgrep priority, Trivy, Gitleaks, Renovate, Cosign; critical findings block | SEC-01, SEC-02, SEC-03 |
| Vitest, Playwright, RTL, Maestro, k6, Schemathesis, risk-based coverage | QA-01 |
| Every PR/MR and deployment checks, axe-core, Lighthouse 90 accessibility/performance, light/dark/responsive and manual checks | QA-02, QA-03, DES-03 |
| Prometheus/Grafana, Sentry mobile, logs, health and correlation IDs | OPS-01 |
| Incident channel, owner, timeline, impact, short postmortem/actions | OPS-02 |
| Scheduled GitHub/GitLab CLI database backups to encrypted R2, separate Storage files, daily and before production migrations | OPS-03 |
| 7 daily/4 weekly/3 monthly, weekly isolated restore, failure alerts, RPO 24h/RTO 4h target | OPS-04 |
| Free tier/open source first, no spending without approval, usage limits, cost model and migration paths | COST-01, COST-02 |
| Standard monorepo structure, ADRs, diagrams, APIs, deployment and runbooks maintained with code | DOC-01, DOC-02 |
| Definition of Done requires passing tests, independent review, docs, acceptance criteria and evidence | GOV-04, QA-04 |

## Implementation decisions and limitations
- Existing organisation v0.2 remains intact as the base; v0.3 adds rules and cross-references rather than replacing role structure or scheduler.
- Central rule catalogue and a stage/owner index avoid duplicating divergent policy across agents. The Markdown evidence register remains human-reviewed; static validation cannot verify real compliance or permissions.
- Earlier staging suggestion is reconciled with the later two-project limit; no third remote project assumed. Restore tests use isolated temporary environments to avoid overwriting development data.
- No production credentials accessible through editable repository workflows; a trusted promotion path must be configured by the founder. Free GitHub does not enforce policy-only review/merge constraints.
- Exact provider pricing, quotas and compatibility must be verified at product implementation time. No paid service or infrastructure was provisioned. No live runtime, app CI, database backup/restore, or host smoke tests were executed.

## v0.4 follow-up audit

| Previously missing or under-specified | Corrected rule(s) |
|---|---|
| Individual technical team files, explicit versioned Swagger UI and API compatibility | DOC-03, ARC-01, ARC-03 |
| Task and stage rule evidence, complete coverage, independent actors | GOV-05 |
| Remote Supabase conflict checks and concrete migration instructions | DAT-09 |
| Scheduled production credentials isolated from agent-editable CI | CIC-07 |
| Backup scope, Storage consistency and recovery validation | OPS-05 |
| Provider-neutral PR/MR and deployment check contract and negative tests | QA-05 |

See `docs/REVIEW_V04.md` for remaining implementation gaps and decisions.
