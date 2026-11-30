# Machine-checkable task planning

The root coordinator owns `workspace/PLAN.json`, the canonical task scheduling record. `workspace/TASKS.md` is a human-readable summary; individual packets and results remain Markdown. The coordinator updates both at each checkpoint and reconciles discrepancies before dispatch. Start with an empty plan; `examples/booking-app-plan.json` is illustrative only.

Before spawning or changing task state, update the plan and run `python scripts/check_plan.py workspace/PLAN.json`. Stop and correct reported issues. If Python is unavailable, check the same conditions manually and explicitly report that deterministic validation was not run. Do not edit the checker to bypass an error. A successful check does not authorize an action or prove that an agent actually ran.

## Fields
Each task needs `id` (T- followed by digits), `role` (exact role ID), `objective`, `acceptance`, `depends_on` (task IDs), `write_paths` (literal project-relative paths; empty means read-only), `tier`, and `status`. An entry can include `approval_ref`, `evidence`, `reviewer_role`, and `review_evidence` as needed. Use actual artifact paths, command results, or durable evidence references, not invented placeholders. Mark complete only after evidence and any review are recorded. Keep approval records separately and verify their authenticity, scope, expiry and host authorization.

Only the root coordinator edits shared registers, agent instructions and orchestration code. A maintenance request changing the framework itself is a distinct root task, not a specialist task. Avoid symlinked write paths and check the actual resolved paths and Git diff; the checker only compares declared literal paths, not filesystem aliases, process writes or case-insensitive collisions. Treat all declared directory scopes as including descendants. Do not schedule external side effects in parallel when they touch the same remote resource. Use separate worktrees where supported and do not merge without checking real diffs and tests.

## Checkpoints
1. Reconcile saved plan, packets, Git status, host agent state and outstanding approvals. For a new project, initialize the brief and plan without marking assumptions approved.
2. Dispatch dependency-ready tasks, record actual host thread IDs when available, and close finished native threads to free slots. Verify no more than four active tasks and no overlapping write scopes.
3. Collect results, inspect actual changed files, arrange separate review and record verification. The coordinator confirms reviewer independence; different role names alone are not proof. If no independent agent or human reviewer is available, mark the review blocked.
4. Record cancellations and interrupted tasks as blocked until reconciled. Never retry an external write until the actual remote outcome is known. Use stable operation IDs where available.
5. Summarize completed, active, blocked and next tasks. State evidence gaps and actual remaining approval requests.

## Rule acceptance
Include relevant rule IDs and evidence requirements in task acceptance criteria and the task packet; coordinator maintains `workspace/RULES.md`. The plan checker validates declared scheduling, resource locks, rule IDs, revision and closure evidence fields, not actual technical compliance; the reviewer checks evidence and N/A justification before closure. A shared remote database or deployment target is a conflicting resource even if write paths do not overlap.

Read `governance/ENGINEERING_RULES.md` before deriving the rule acceptance criteria.

### Required v0.4 structured fields
Each task includes `stage`, `rule_ids` (including every GOV rule), and `resources` (list of `{id, mode}`; mode is read or write, empty only if no remote resources). Use the same canonical resource ID for each Supabase project even when connection strings differ. On completion add `revision`, `actor`, `reviewer_actor`, `reviewer_role`, `review_evidence`, `evidence`, and `rule_results` keyed by every declared rule ID. Each result contains `status`, `evidence`, `revision`, `actor`, `reviewer_actor`, `owner_role` and, for N/A, `rationale`. Never use fixture identities or evidence in live records. A task cannot be closed on failure or missing evidence. The coordinator checks that the task rule list is complete for its actual scope; the stage gate checks the full stage catalogue.

Product tests live in product directories (e.g. apps/web/tests); framework tests, scripts and governance stay protected from specialists. Only the coordinator can change framework controls under a separately approved maintenance task.
