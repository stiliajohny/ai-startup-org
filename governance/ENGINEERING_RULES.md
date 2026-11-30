# Engineering and product rules — v0.4

These rules implement the founder's agreed technical standards from the 30 November 2026 interview. Apply across all operating modes, including prototypes and existing products, proportionately to actual components. Defaults may be changed only with a documented, founder-approved justification. Exclusive choices (Cloudflare AI Gateway, Stripe, native SQL, English-only) require explicit policy revision. Optional services are not mandatory infrastructure. Existing products require a gap analysis and migration plan rather than destructive rewrites. Security, permissions and evidence gates are not optional. No credentials or paid resources are provisioned by this policy.

Each rule defines scope, owners and evidence. The Chief of Staff must map applicable rule IDs to each task and stage, record pass/fail/blocked/N/A with justification, and require independent verification. An owner may implement or coordinate; a separate reviewer validates. Review-only roles remain read-only. The JSON file is the canonical catalogue; the readable view is generated from it.

## GOV-01 — Authority

**Stages:** Discovery, Feasibility, Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** chief-of-staff, independent-reviewer.

Founder is final decision-maker. Scope every assignment, preserve decisions, use only necessary specialists, max four active/open agents, no recursive delegation and at most two retries before escalation. No agent approves its own work; independent review requires separate actor and evidence. If unavailable, block and request human review.

**Evidence:** Task packet, actual actor IDs, independent review and decision register.

## GOV-02 — Permissions

**Stages:** Discovery, Feasibility, Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** chief-of-staff, independent-reviewer.

Research, coding and tests within scope; controlled environment changes only within explicit limits. Obtain founder approval for spending, production/public release, destructive actions, material architecture changes and legal commitments. No development agent may access production credentials. Host permissions, not role prompts, enforce boundaries.

**Evidence:** Runtime preflight, scoped approvals and actual credential isolation.

## GOV-03 — Traceability

**Stages:** Discovery, Feasibility, Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** chief-of-staff, independent-reviewer.

All applicable rules must be mapped to task acceptance criteria and stage gates. Record rule ID, status, evidence, owner, reviewer and any approved exception. Missing evidence is blocked; no silent omissions or self-approval. N/A requires a reason and reviewer. Rule exceptions require founder approval and ADR; exclusive choices are not replaceable without explicit policy revision.

**Evidence:** Rule applicability register, gate records and task evidence.

## GOV-04 — Definition of Done

**Stages:** Discovery, Feasibility, Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** chief-of-staff, independent-reviewer.

Before closing a task, meet acceptance criteria, pass applicable tests, independent review, security and accessibility checks, and update documentation. Record exact commands, outputs, tested revision, risks and approval if needed. Failed/missing checks block closure/release; distinguish code completion from actual deployment.

**Evidence:** PR/MR, test reports, docs diff, reviewer identity and gate decision.

## ARC-01 — Preferred stack

**Stages:** Feasibility, Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** cto, solution-architect, backend-engineer, frontend-engineer, mobile-engineer, devops-engineer.

Use agreed default stack unless a justified, founder-approved exception is recorded. Prefer modular monorepo and extend Next.js backend rather than introducing standalone services without need. Separate presentation, business logic and data access; share types and reusable components. The architect documents and approves technical recommendations; the founder approves material exceptions. Technical teams must maintain a per-product stack inventory, including chosen technologies, versions, rationale, owner, approved alternatives and integration boundaries.

**Evidence:** Architecture diagram, ADR and repository structure. Role-specific stack records and architecture approval.

## ARC-02 — Frontend

**Stages:** Feasibility, Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** cto, solution-architect, backend-engineer, frontend-engineer, mobile-engineer, devops-engineer.

Next.js and strict TypeScript for web; no unjustified any. Tailwind for theme and styling foundation; separate component library from theme. Prefer shadcn/ui, with Radix UI, Headless UI, Material UI, Chakra UI or Mantine supported alternatives. Do not mix libraries unnecessarily.

**Evidence:** Package manifest, architecture decision and UI implementation.

## ARC-03 — Backend

**Stages:** Feasibility, Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** cto, solution-architect, backend-engineer, frontend-engineer, mobile-engineer, devops-engineer.

Default Next.js server-side backend with explicit service boundaries; use persistent Render service only when required. Version REST APIs, maintain backward and forward compatibility where feasible, document breaking changes and deprecation, validate requests and responses with Zod and enforce authentication/authorization at the server. Maintain a versioned Swagger/OpenAPI specification alongside implementation, with generated or interactive Swagger UI documentation appropriate to the API audience. Use explicit API versioning (e.g. /api/v1), check both old-client/new-server and new-client/old-server compatibility where supported, publish deprecation and migration guidance. Protect internal API docs; do not expose secrets.

**Evidence:** Versioned OpenAPI/Swagger, contract tests, authentication tests and compatibility report. Versioned spec and Swagger UI, compatibility matrix and breaking-change report.

## ARC-04 — Mobile

**Stages:** Feasibility, Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** cto, solution-architect, backend-engineer, frontend-engineer, mobile-engineer, devops-engineer.

React Native, Expo, TypeScript and Expo Router preferred. NativeWind for styling; React Native Paper supported for components. Share domain logic and design tokens with web, not platform-specific code.

**Evidence:** Expo config, shared packages and native platform tests.

## ARC-05 — Development tooling

**Stages:** Feasibility, Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** cto, solution-architect, backend-engineer, frontend-engineer, mobile-engineer, devops-engineer.

Bun primary package manager; pnpm fallback only when justified by compatibility. Turborepo monorepo, ESLint, Prettier, strict TypeScript, Zod validation, Storybook component documentation. Commit lockfiles and pin tool versions. Conventional Commits and semantic versioning.

**Evidence:** Tool configuration, lockfile, lint and typecheck results.

## ARC-06 — Language

**Stages:** Feasibility, Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** cto, solution-architect, backend-engineer, frontend-engineer, mobile-engineer, devops-engineer.

English only across product UI, documentation and communications. No internationalisation libraries or translation infrastructure unless founder explicitly changes the product rule.

**Evidence:** UI review and dependency check.

## ARC-07 — Product foundation

**Stages:** Feasibility, Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** cto, solution-architect, backend-engineer, frontend-engineer, mobile-engineer, devops-engineer.

Every app has reusable account management, profiles, notification preferences, admin dashboard and audit-log foundation. Enable only features required by product; do not expose unused or unauthorized features.

**Evidence:** PRD feature matrix, role checks and reusable modules.

## DES-01 — Theme system

**Stages:** Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** design-director, ui-designer, brand-designer, frontend-engineer, mobile-engineer, accessibility-specialist.

Central semantic design tokens for colours, typography, spacing, radius and component states, mapped into Tailwind and chosen component libraries. Share tokens across web/mobile, avoid hardcoded component colours and preserve branding when swapping libraries.

**Evidence:** Design system and component documentation.

## DES-02 — Presets

**Stages:** Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** design-director, ui-designer, brand-designer, frontend-engineer, mobile-engineer, accessibility-specialist.

Support Graphite (default), Nordic, Indigo, Emerald and Warm Stone. Each supports light/dark/system, persistent user selection and system changes. Graphite is minimal; Nordic technical; Indigo SaaS; Emerald healthcare; Warm Stone premium. All presets are available, product may expose appropriate choices. Persist both preset and appearance independently. Test system theme changes, refresh/restart and account preference synchronization where implemented; supply contrast-checked semantic error/success/warning/focus tokens. Do not silently drop any of the five supported presets.

**Evidence:** Theme configuration, screenshots and persistence tests. Preset × mode × viewport matrix, persistence and contrast tests.

## DES-03 — Accessibility

**Stages:** Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** design-director, ui-designer, brand-designer, frontend-engineer, mobile-engineer, accessibility-specialist.

WCAG 2.2 AA target across applicable interfaces, both modes, all enabled presets and desktop/tablet/mobile layouts. Use semantic elements, keyboard navigation, focus, contrast and screen reader labels. Automated checks alone do not establish compliance.

**Evidence:** axe-core/Playwright reports, manual keyboard and screen reader review, contrast results.

## DES-04 — Design documentation

**Stages:** Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** design-director, ui-designer, brand-designer, frontend-engineer, mobile-engineer, accessibility-specialist.

Maintain DESIGN_SYSTEM.md, UI_COMPONENTS.md and THEME_PRESETS.md in product documentation, with token meanings, usage, theme previews and accessibility states.

**Evidence:** Versioned design docs and Storybook.

## DAT-01 — Database

**Stages:** Architecture, Build, Validation, Launch, Operate. **Owners:** data-engineer, backend-engineer, devops-engineer, security-engineer.

Supabase PostgreSQL standard; self-hosted Supabase/PostgreSQL supported for portability. Native SQL only, no ORM including Drizzle. Supabase clients may be used. Generated TypeScript DB types must track schema.

**Evidence:** SQL migrations, dependency check and type generation evidence.

## DAT-02 — Supabase layout

**Stages:** Architecture, Build, Validation, Launch, Operate. **Owners:** data-engineer, backend-engineer, devops-engineer, security-engineer.

All Supabase-specific configuration, migrations, seeds, functions, database tests, generated DB types, backup scripts and instructions reside under one top-level supabase/ folder. README explains local/remote setup, creating/applying migrations, environment selection, seed/reset safety, rollback, backup and restore.

**Evidence:** Repository tree, supabase README and migration review.

## DAT-03 — Authentication

**Stages:** Architecture, Build, Validation, Launch, Operate. **Owners:** data-engineer, backend-engineer, devops-engineer, security-engineer.

Supabase Auth default. Keycloak preferred self-hostable alternative when SAML/SSO required; Authentik supported alternative. Verify provider capabilities and pricing before selection; enforce server auth/authz and least privilege.

**Evidence:** Auth ADR, session and authorization tests.

## DAT-04 — Tenancy

**Stages:** Architecture, Build, Validation, Launch, Operate. **Owners:** data-engineer, backend-engineer, devops-engineer, security-engineer.

Support single or multi-tenant according to product requirements. Multi-tenant shared PostgreSQL with strict RLS, organisation membership, invitations and granular RBAC. Version RLS in migrations, test cross-tenant access and deny-by-default. Never trust client-provided tenant or user-editable metadata for authorization.

**Evidence:** RLS policies, negative tests and tenant isolation evidence.

## DAT-05 — Remote-first development

**Stages:** Feasibility, Architecture, Build, Validation, Launch, Operate. **Owners:** data-engineer, backend-engineer, devops-engineer, security-engineer.

Two primary separate remote Supabase projects: development for authorised schema changes, repeatable synthetic seeds, auth/integration testing; production isolated, modifications only through approved release path. Optional local Supabase Docker and optional preview branching when cost-approved; no required third project or dedicated staging. Explicit project refs and separate environment credentials, never production data in dev.

**Evidence:** Environment map, credentials boundary and connection-target verification.

## DAT-06 — Concurrency and seeds

**Stages:** Feasibility, Architecture, Build, Validation, Launch, Operate. **Owners:** data-engineer, backend-engineer, devops-engineer, security-engineer.

Serialize shared remote database changes through Chief of Staff and data engineer; isolate tests/worktrees as needed. Version migration history, use idempotent synthetic seeds, prevent destructive reset of remote shared/production DB. Validate migrations against clean isolated database; pin Supabase CLI. Verify actual remote outcome before retry.

**Evidence:** Migration ledger, seed tests, project ref and test results.

## DAT-07 — Migration safety

**Stages:** Feasibility, Architecture, Build, Validation, Launch, Operate. **Owners:** data-engineer, backend-engineer, devops-engineer, security-engineer.

Use backward-compatible expand/contract changes, validate compatibility with previous release; plan data migrations, pre-change backup and rollback or forward fix. Production migration requires founder approval, restricted executor and checked target. Protect authentication, storage metadata and custom schemas in migrations.

**Evidence:** Migration test, backup ID, recovery plan and production approval.

## DAT-08 — Data protection

**Stages:** Feasibility, Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** data-engineer, backend-engineer, devops-engineer, security-engineer.

GDPR by design, data minimisation, retention and secure deletion, encryption in transit/at rest, audit relevant access, no real customer data in tests. Verify data lifecycle and permissions.

**Evidence:** Data inventory, RLS, retention and privacy review.

## INF-01 — Managed-first

**Stages:** Feasibility, Architecture, Build, Validation, Launch, Operate. **Owners:** solution-architect, devops-engineer, platform-security-director, sre-engineer, finance-specialist.

Vercel primary for Next.js web/API/serverless; Render for persistent services/workers. Supabase for data/auth/storage. No Kubernetes or dedicated infrastructure assumed; AWS usage limited to justified needs. Managed-first, self-deployable using Docker and Kubernetes without mandatory platform-specific dependencies; document provider-specific differences.

**Evidence:** Deployment architecture, portability and cost assessment.

## INF-02 — Cloudflare

**Stages:** Feasibility, Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** solution-architect, devops-engineer, platform-security-director, sre-engineer, finance-specialist.

Cloudflare standard for DNS, CDN and WAF. Use appropriate TLS, origin protection and cache controls. Terraform manages applicable infrastructure including Cloudflare; document resources not supported or manually managed. No infrastructure apply outside authorized scope.

**Evidence:** Terraform plan, DNS/TLS/WAF review and ADR.

## INF-03 — Containers and Kubernetes

**Stages:** Feasibility, Architecture, Build, Validation, Launch, Operate. **Owners:** solution-architect, devops-engineer, platform-security-director, sre-engineer, finance-specialist.

Provide reproducible Docker deployment and Kubernetes manifests or Helm where applicable; Kubernetes is optional execution target, not a prerequisite. Health checks, resource limits and rollback instructions. Avoid provisioning clusters merely to meet baseline.

**Evidence:** Docker build, deployment docs and optional manifest validation.

## INF-04 — Caching and locks

**Stages:** Feasibility, Architecture, Build, Validation, Launch, Operate. **Owners:** solution-architect, devops-engineer, platform-security-director, sre-engineer, finance-specialist.

Redis for cache, rate limiting and distributed locks where needed; Upstash managed Redis preferred for serverless. Use bounded TTLs and safe failure handling. No mandatory Redis for simple products.

**Evidence:** Cache design, rate-limit tests and cost estimate.

## INF-05 — Asynchronous jobs

**Stages:** Feasibility, Architecture, Build, Validation, Launch, Operate. **Owners:** solution-architect, devops-engineer, platform-security-director, sre-engineer, finance-specialist.

BullMQ only where a persistent Render/Kubernetes worker exists. Use managed-compatible serverless messaging (e.g. Upstash) and Vercel Cron for managed scheduled work, Kubernetes CronJobs when deployed there. Ensure retries, idempotency, monitoring and durable job/business records in PostgreSQL as required.

**Evidence:** Worker lifecycle, schedule, retry tests and operational runbook.

## INF-06 — Secrets

**Stages:** Feasibility, Architecture, Build, Validation, Launch, Operate. **Owners:** solution-architect, devops-engineer, platform-security-director, sre-engineer, finance-specialist.

Local .env.local excluded from Git, .env.example documents placeholders. Vercel/Render native env/secrets, Docker runtime env/env files, GitHub Secrets/GitLab protected variables where available, OIDC short-lived credentials where supported. Validate with Zod; never leak secrets in logs/client bundles.

**Evidence:** Env schema, secret scan and runtime config review.

## INF-07 — Kubernetes secrets

**Stages:** Feasibility, Architecture, Build, Validation, Launch, Operate. **Owners:** solution-architect, devops-engineer, platform-security-director, sre-engineer, finance-specialist.

Use External Secrets Operator with HashiCorp Vault as standard wherever possible for Kubernetes only. Least privilege policies, Kubernetes authentication and rotation; apps consume injected environment variables, not direct Vault. Native K8s Secrets only where justified, encrypted at rest; no Vault requirement for managed hosting.

**Evidence:** Secret references, provider policy and rotation test.

## INT-01 — File storage

**Stages:** Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** solution-architect, backend-engineer, mobile-engineer, security-engineer.

Supabase Storage default; Cloudflare R2 or self-hosted S3-compatible storage alternatives. Authorization, signed URLs as appropriate, retention and separate object backups.

**Evidence:** Bucket/access policies, storage tests and cost review.

## INT-02 — Communications

**Stages:** Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** solution-architect, backend-engineer, mobile-engineer, security-engineer.

Resend for transactional email; Expo Push Notifications for mobile; Supabase Realtime for in-app notification delivery, durable records where needed. Central opt-in preferences, delivery tracking, retry and consent handling.

**Evidence:** Delivery integration tests and preference checks.

## INT-03 — AI gateway

**Stages:** Feasibility, Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** solution-architect, backend-engineer, mobile-engineer, security-engineer.

Cloudflare AI Gateway is the exclusive gateway for all model calls; no direct-provider bypass or alternative gateway. Vercel AI SDK for application integration; commercial OpenAI, Anthropic, Gemini and compatible local Ollama/self-hosted models through gateway only. If unsupported, block and escalate rather than bypass.

**Evidence:** Gateway configuration, outbound routing evidence and model compatibility test.

## INT-04 — AI governance

**Stages:** Feasibility, Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** solution-architect, backend-engineer, mobile-engineer, security-engineer.

AI optional; pgvector for vector search, MCP for external tools when applicable, Zod structured outputs, configurable model selection/fallback by cost, capability, latency, privacy; usage/token limits and tracking, sensitive data protection, explicit tool permissions.

**Evidence:** Model routing tests, privacy review and cost limits.

## INT-05 — Payments

**Stages:** Feasibility, Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** solution-architect, backend-engineer, mobile-engineer, security-engineer.

Stripe exclusively for payment/billing integrations; optional feature, subscriptions, one-off, usage-based, invoicing and customer self-service as needed. Verify signatures, idempotency, reconciliation, authorization and test mode before production.

**Evidence:** Stripe test events, webhook tests and billing approval.

## INT-06 — Feature flags

**Stages:** Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** solution-architect, backend-engineer, mobile-engineer, security-engineer.

OpenFeature abstraction; PostHog default, LaunchDarkly optional alternative if justified within free/budget constraints. Environment variables for static configuration. Flags default safe and cannot replace auth; track ownership and remove stale flags.

**Evidence:** Provider adapter, targeting tests and flag inventory.

## INT-07 — Analytics

**Stages:** Feasibility, Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** solution-architect, backend-engineer, mobile-engineer, security-engineer.

Cloudflare Web Analytics default for marketing sites; PostHog default web/mobile product analytics; Umami preferred self-hosted option, Amplitude or Mixpanel optional advanced alternatives. Shared analytics abstraction, privacy-conscious events, consent where required and no secret/PII collection by default.

**Evidence:** Event schema, consent and privacy tests, provider decision.

## CIC-01 — CI providers

**Stages:** Architecture, Build, Validation, Launch, Operate. **Owners:** devops-engineer, platform-security-director, qa-engineer, security-engineer.

GitHub Actions primary, GitLab CI supported. Shared scripts/templates for lint, types, tests, security scans, OpenAPI validation/breaking-change detection, Terraform validation/plan, builds, versioned releases and Vercel/Kubernetes deployment when applicable. Pin dependencies/actions; protect secrets. Include Render deployments where used, and EAS workflows when mobile is present. Run on PR/MR, merged revision and applicable deployment candidate; publish reports and fail closed for missing required jobs. Avoid duplicate logic by calling repository-owned shared scripts from both CI providers.

**Evidence:** Pipeline configs, shared scripts and run evidence. Workflow trigger/job matrix including exact revision and required report outputs.

## CIC-02 — Git strategy

**Stages:** Architecture, Build, Validation, Launch, Operate. **Owners:** devops-engineer, platform-security-director, qa-engineer, security-engineer.

Trunk-based main, short-lived feature branches and isolated Git worktrees for agents. Mandatory PR/MR and independent review as agent policy; use native branch protection when available but do not assume it on private GitHub Free repos. Husky hooks supplementary, bypassable. No permanent develop branch unless justified.

**Evidence:** Git history, PR review, CI evidence and repo settings.

## CIC-03 — Environments

**Stages:** Architecture, Build, Validation, Launch, Operate. **Owners:** devops-engineer, platform-security-director, qa-engineer, security-engineer.

Local Bun and optional Docker Compose; optional isolated preview deployments; automatic deployment to remote development after merge. Two remote Supabase projects only by default, staging-like tests use isolated local/preview or shared dev with coordination. Never auto-promote main to production.

**Evidence:** Vercel/Render environment mapping, distinct credentials and deployment logs.

## CIC-04 — Production release

**Stages:** Architecture, Build, Validation, Launch, Operate. **Owners:** devops-engineer, platform-security-director, qa-engineer, security-engineer.

Explicit founder-approved promotion of exact tested revision, manual Vercel production promotion (disable automatic production deployment), equivalent controls for Render/Kubernetes. Keep production credentials out of agent-accessible repos/runners; use trusted human-controlled deployment path. Recheck CI and accessibility results for revision before promotion; a GitHub Free merge may bypass policy but not authorize release.

**Evidence:** Approval, immutable revision, CI artifact and production deployment evidence.

## CIC-05 — Rollback/versioning

**Stages:** Architecture, Build, Validation, Launch, Operate. **Owners:** devops-engineer, platform-security-director, qa-engineer, security-engineer.

Semantic versioning, Conventional Commits, automated changelogs and tags. Redeploy previous known-good release; migrations compatible with prior version or approved forward fix. Document and test rollback; do not assume destructive rollback is safe.

**Evidence:** Release tag, rollback runbook and recovery test.

## CIC-06 — Mobile delivery

**Stages:** Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** devops-engineer, platform-security-director, qa-engineer, security-engineer, mobile-engineer.

Expo EAS Build and Submit for iOS/Android; TestFlight and Google Play testing tracks before release. EAS Update OTA primary for compatible JS/assets, distinct development/preview/production channels, runtime version matching, staged rollout and rollback. Native rebuild for native code/dependencies/permissions/runtime changes; comply with store policies. Production OTA requires same approval and gates. Prefer OTA for compatible fixes and features; native store release is required also for changes incompatible with OTA policy or runtime. Test the exact update against its matching native runtime and both platforms before production promotion.

**Evidence:** EAS build/update IDs, channel/runtime check, test evidence and approval.

## SEC-01 — Security baseline

**Stages:** Feasibility, Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** security-engineer, platform-security-director, backend-engineer, independent-reviewer.

OWASP controls, least privilege, secure defaults, threat modelling, encryption at rest/in transit, audit logs, GDPR by design. Review auth, authorization, tenant isolation, API and supply-chain risks.

**Evidence:** Threat model, security review and audit evidence.

## SEC-02 — Security tooling

**Stages:** Architecture, Build, Validation, Launch, Operate. **Owners:** security-engineer, platform-security-director, backend-engineer, independent-reviewer.

Semgrep priority SAST; Trivy container, dependency and infrastructure scanning; Gitleaks secret detection; Renovate dependency updates; Cosign image signing and verification for container releases. Integrate both CI providers. Do not require OWASP ZAP or CycloneDX as agreed defaults; optional only if justified.

**Evidence:** Scan reports, Renovate config and signature verification.

## SEC-03 — Security gates

**Stages:** Architecture, Build, Validation, Launch, Operate. **Owners:** security-engineer, platform-security-director, backend-engineer, independent-reviewer.

Critical vulnerabilities or correctness failures block release; record severity, remediation, evidence and any approved lawful residual risk. No scan is a substitute for secure design. Never treat risk acceptance as a passed test.

**Evidence:** Findings register, remediation and independent security review.

## QA-01 — Test stack

**Stages:** Definition, Build, Validation, Launch, Operate. **Owners:** qa-director, qa-engineer, accessibility-specialist, independent-reviewer, mobile-engineer, frontend-engineer, backend-engineer, data-engineer.

Vitest unit/integration, React Testing Library component, Playwright web E2E, Maestro mobile E2E, k6 performance/load, Schemathesis OpenAPI contract. Validate Maestro in actual mobile environment. Risk-based coverage, not arbitrary percentages; include negative auth/authz, tenant and backward compatibility tests.

**Evidence:** Test matrix, results and actual execution environment.

## QA-02 — Every PR/MR

**Stages:** Definition, Build, Validation, Launch, Operate. **Owners:** qa-director, qa-engineer, accessibility-specialist, independent-reviewer.

Run applicable unit/integration/E2E, security scans, lint/type, API contract, accessibility and performance checks on each PR/MR. For mobile or backend-only scopes use applicable checks, document justified N/A. CI failure blocks automatic release promotion; unprotected private GitHub Free merges remain bypassable.

**Evidence:** CI checks tied to exact commit, N/A reasons, PR reports.

## QA-03 — Every deployment

**Stages:** Definition, Build, Validation, Launch, Operate. **Owners:** qa-director, qa-engineer, accessibility-specialist, independent-reviewer, mobile-engineer, frontend-engineer, devops-engineer.

Run accessibility validation at PR/MR and each deployment, including production candidate pre-promotion and post-deploy smoke; axe-core + Playwright WCAG 2.2 AA checks, Lighthouse CI minimum 90 accessibility AND performance on representative web routes, both light/dark and responsive layouts. Test all exposed theme presets, native accessibility separately. Report regressions in PR/MR; manual keyboard and screen reader before major releases. Run regression tests on production candidate before approval and deployed revision afterwards, and record any failure as an incident with rollback assessment. Native apps use platform/device accessibility tests rather than treating Lighthouse as native proof.

**Evidence:** Lighthouse/axe reports, theme/device matrix and manual test evidence. Commit/build/update identifiers and deployment-specific checks.

## QA-04 — Independent review

**Stages:** Definition, Build, Validation, Launch. **Owners:** qa-director, qa-engineer, accessibility-specialist, independent-reviewer.

QA director/independent reviewer evidence-only roles, no write or command execution; authorized QA engineer executes tests and provides raw evidence. Independent review must cover acceptance criteria, actual diff, scope and exact tested revision. Failed or unverified results block closure.

**Evidence:** Reviewer ID, diff, test artifacts and recorded findings.

## OPS-01 — Observability

**Stages:** Feasibility, Architecture, Build, Validation, Launch, Operate. **Owners:** sre-engineer, devops-engineer, platform-security-director, data-engineer, mobile-engineer, backend-engineer.

Prometheus metrics and alert rules, Grafana dashboards, Sentry for mobile error tracking. Structured logs, health endpoints and request correlation IDs across applicable services. Managed-first collection/hosting; no requirement to self-host monitoring without infrastructure, record gaps and approved operating plan.

**Evidence:** Dashboard/alert configs, health/log tests and mobile error test.

## OPS-02 — Incident response

**Stages:** Feasibility, Architecture, Build, Validation, Launch, Operate. **Owners:** sre-engineer, devops-engineer, platform-security-director, data-engineer.

Lightweight incident standard: clear owner, incident channel, timeline, customer impact, mitigation, communication, short blameless postmortem and tracked action items. Escalate sensitive/public communications or production changes to founder as needed.

**Evidence:** Incident runbook, record and postmortem template.

## OPS-03 — Backups

**Stages:** Feasibility, Architecture, Build, Validation, Launch, Operate. **Owners:** sre-engineer, devops-engineer, platform-security-director, data-engineer.

Supabase free-tier off-site backups via scheduled GitHub Actions, GitLab CI alternative; Supabase CLI native logical exports of roles/schema/data, include auth and other needed data in verified scope, separate actual Storage object backup. Daily and before production migrations; encrypt and store in Cloudflare R2, restrict keys, verify checksums and backup completeness, no customer data in CI artifacts.

**Evidence:** Backup workflow, object manifest, encrypted archive and success logs.

## OPS-04 — Retention and restoration

**Stages:** Feasibility, Architecture, Build, Validation, Launch, Operate. **Owners:** sre-engineer, devops-engineer, platform-security-director, data-engineer.

Proposed agreed retention baseline seven daily, four weekly, three monthly within approved limits. Weekly automated restore test into isolated ephemeral/local environment (not shared dev/prod), validate schema, auth, RLS, storage and sample integrity. Alert failed/missed backups; initial RPO 24h and RTO 4h targets contingent on measured restoration. Escalate inability to meet targets or cost; no unapproved paid services.

**Evidence:** Retention policy, restore report, measured RPO/RTO and alerts.

## COST-01 — Free-tier first

**Stages:** Discovery, Feasibility, Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** finance-specialist, business-operations-director, cto, devops-engineer.

Prioritise free tiers/open-source; target zero infrastructure cost during prototype where safe, avoid paid services without founder approval. Verify current pricing/quotas and terms before provisioning; use spending alerts and usage limits where supported.

**Evidence:** Current provider pricing/limits, cost assumptions and approval record.

## COST-02 — Cost modelling

**Stages:** Discovery, Feasibility, Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** finance-specialist, business-operations-director, cto, devops-engineer.

Maintain COST_MODEL.md per product with estimated monthly operating costs at different traffic/user volumes, thresholds and migration path before free-tier limits exceeded. Minimise unnecessary workers/services/queries. Architect, DevOps and finance jointly review.

**Evidence:** Cost model and threshold monitoring.

## DOC-01 — Repository structure

**Stages:** Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** chief-of-staff, cto, solution-architect, product-manager, devops-engineer.

Standard monorepo with apps/web, apps/mobile, shared packages, supabase/, infrastructure Terraform/Kubernetes and docs as applicable. Keep Supabase files together. Do not create unused runtime infrastructure; maintain explicit N/A decisions for absent products/components.

**Evidence:** Repo tree and architecture/feature applicability.

## DOC-02 — Documentation

**Stages:** Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** chief-of-staff, cto, solution-architect, product-manager, devops-engineer.

Maintain architecture diagrams, ADRs, versioned API docs, deployment instructions, security policies, operational runbooks, design system, cost model and database README alongside code. Include local/remote dev, migration, backups, incident and rollback instructions. Update with every relevant change.

**Evidence:** Documentation diff and independent review.

## GOV-05 — Machine-checkable applicability and closure

**Stages:** Discovery, Feasibility, Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** chief-of-staff, independent-reviewer, qa-director.

Every task must declare lifecycle stage and canonical rule IDs including universal GOV rules. The coordinator runs the task checker before dispatch or transition. Every closed task needs per-rule results, evidence, actual distinct reviewer identity and revision. Every passing stage checkpoint must enumerate all stage-mapped rules, including individually justified N/A entries; no silent omission, fabricated evidence, or N/A for universal GOV rules. The stage checker validates record completeness only; verify evidence and actual authority separately.

**Evidence:** Validated PLAN.json and stage-gate record, actual review evidence and revision.

## DAT-09 — Shared environment locking and Supabase runbook

**Stages:** Feasibility, Architecture, Build, Validation, Launch, Operate. **Owners:** data-engineer, backend-engineer, devops-engineer, chief-of-staff.

Declare non-secret canonical project refs as shared resources in task plans for all remote database operations. Serialize mutations and conflicting tests across agents even with disjoint files. Before any command verify target dev/prod ref, expected migration history, credentials and permitted operation. Keep version-controlled, reproducible SQL migrations, idempotent synthetic seeds and generated types in supabase/. The supabase/README.md contains concrete commands with environment placeholders, migration creation and apply, safety checks, clean reset only locally, rollback/forward fix, backup and restore. Production migrations run only through restricted approved path; do not use service-role or DB credentials from frontend.

**Evidence:** Resource lock declarations, runbook, target confirmation, migration history and isolated test results.

## CIC-07 — Trusted scheduled operations on free GitHub

**Stages:** Architecture, Build, Validation, Launch, Operate. **Owners:** devops-engineer, security-engineer, platform-security-director, sre-engineer, data-engineer.

Resolve the tension between unprotected private repos and scheduled production backups: production database, R2 backup and release secrets must never be exposed to workflows editable by development agents. Use a separate founder-controlled operations repository or equivalent isolated runner/workflow with restricted writers and credentials; GitHub Actions preferred, GitLab CI supported. Schedule daily backups, pre-migration backups and weekly restore checks there, not in an agent-writable workflow. Restrict read/export credentials to verified backup needs, R2 permissions to approved bucket/prefix; if complete export needs elevated credentials, isolate them and escalate. Verify schedule delays, missed runs and actual alert delivery. Do not assume encrypted CI secrets are a security boundary against workflow editors.

**Evidence:** Trust-boundary ADR, repository/runner access review, scheduled run and alert evidence; proof agent cannot edit credential-bearing workflow.

## OPS-05 — Database and object recovery procedure

**Stages:** Architecture, Build, Validation, Launch, Operate. **Owners:** sre-engineer, devops-engineer, data-engineer, security-engineer.

Use Supabase CLI logical export with explicit roles, schema and data scopes; verify managed/auth schema coverage and migration history, using supported procedures for excluded objects rather than claiming a full project snapshot. Back up Storage objects separately with a manifest and validate consistency with metadata. Store encrypted archives and checksums in R2; keys separated from backups. Restore into isolated temporary Supabase-compatible environment, never shared development or production for a drill. Verify login/auth, RLS, storage downloads, integrity, schema/version, functions and recovery time. Keep backup scripts and restore instructions in supabase/backups/. Document configuration/secrets that require separate secure recovery, and limitations of logical dumps (no automatic PITR).

**Evidence:** Backup scope manifest, restore test report, integrity checks and measured RPO/RTO, documented exclusions.

## DOC-03 — Individual technical team documentation

**Stages:** Definition, Architecture, Build, Validation, Launch, Operate. **Owners:** cto, solution-architect, frontend-engineer, backend-engineer, mobile-engineer, data-engineer, devops-engineer, security-engineer, qa-engineer, sre-engineer, design-director.

Each technical team maintains its own product stack and responsibilities in docs/engineering/ (frontend, backend/API, mobile, database/auth, infrastructure/DevOps, security, QA, observability). Include chosen versions, configuration locations, architecture/ADR, applicable rule IDs, required checks, runbooks and justified N/A items. Shared design and cost docs remain authoritative; link, do not fork decisions. Do not confuse canonical role instructions with product implementation evidence.

**Evidence:** Per-team technical files, updated stack manifest and review of drift against ADRs.

## QA-05 — Reusable CI and deployment acceptance contract

**Stages:** Architecture, Build, Validation, Launch, Operate. **Owners:** qa-engineer, devops-engineer, security-engineer, accessibility-specialist, mobile-engineer, independent-reviewer.

Before a product is ready, implement a provider-neutral check contract invoked by GitHub Actions or GitLab CI. Each applicable required check reports pass/fail/blocked, tool version, exact revision, artifact/log and justified N/A if absent; missing evidence fails the release gate. Include unit/integration, web and mobile E2E, component, API contract/breaking changes, accessibility (axe/Playwright and native), Lighthouse accessibility and performance >=90 for web, k6, scans, Terraform and migration checks. Keep PR and deployment results separate and re-run for changed revisions. Test pipelines with deliberate failure before relying on gates; no claim of enforced merges on GitHub Free.

**Evidence:** Product CI config and check manifest, intentionally failing test run, PR/MR and deployment evidence tied to revision.

## Theme palette reference
The exact agreed initial light/dark token colours are in `governance/THEME_PRESETS.json`. They are design starting points, not proof of WCAG contrast; adapt semantic state tokens where tests require it.
