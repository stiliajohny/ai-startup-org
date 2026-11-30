# Second review — v0.2

Reviewed v0.1 source, governance, task contracts, role definitions, skill procedures, adapters and validator. Rechecked the current Codex and Cursor subagent documentation and Claude Code tool configuration guidance. Original v0.1 archive is unchanged.

| Finding | Change | Remaining limit |
|---|---|---|
| Markdown task lists cannot detect cycles, overlapping edits or missing dependencies | JSON plan and deterministic checker; wired into root workflow | Checks declared data only; not a scheduler or filesystem monitor |
| Reviewers could edit the work they review | Evidence-only instructions and native capability reductions on all three hosts | Host controls must be verified; Codex inherits permissions and MCP access |
| Role instructions could imply recursive delegation was permissible | All canonical specialists now route requests back to root | Prompt policy, not a guaranteed runtime depth limit |
| Agent selection too broad | Explicit routing table and minimal-team rule | Actual agent dispatch needs host confirmation |
| Open threads and interrupted tasks could exhaust concurrency or repeat actions | Close completed threads, reconcile host/Git state, block uncertain retries | No independent process supervisor or remote reconciliation service |
| No recorded host capability preflight | Runtime checklist and smoke-test additions | Real agent hosts unavailable here |
| Approval/evidence records could be mistaken for enforcement | Explicit distinction between presence checks, authorization, evidence authenticity and independence | Founder and actual host controls remain responsible |

## Validation
- Generated adapters checked against canonical sources, 33 roles per platform and 13 skills.
- Empty project plan and illustrative booking plan validated.
- 18 automated plan tests cover valid and invalid input, role IDs, graph cycles, readiness, scope conflicts, concurrency, protected paths, approval references, evidence and independent review records.
- No live Codex, Claude Code or Cursor runtime test performed. No claim of autonomous operation or actual security isolation.

## Further improvements, in priority order
1. Run host acceptance tests in a disposable repository on the intended Codex version, then Claude Code and Cursor. Measure actual delegation, cost, latency, review accuracy and permission behavior.
2. Introduce an optional conflict-safe installer/upgrader for existing repositories. Current installation is manual and must preserve user instructions/configuration.
3. Evaluate a separate runner only if scheduling, durable job execution, atomic state transitions, actual write isolation, or cost enforcement is required. Keep the Markdown-first interface.
4. Add product-specific teams (sales/customer success, support, specialist domain experts) only after evidence of need. No role expansion was necessary to address this pass's findings.

Sources: [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents), [Cursor subagents](https://cursor.com/docs/subagents), [Claude Code subagents](https://code.claude.com/docs/en/sub-agents). Checked 30 November 2026.
