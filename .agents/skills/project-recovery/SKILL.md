---
name: project-recovery
description: "Resume work after interruption or handover without duplicating actions."
---

# Project Recovery

## Procedure
1. Read project, tasks, decisions, approvals, risks and gates.
2. Inspect actual repository diff and artifact state; verify pending operations rather than assuming success.
3. Reconcile statuses and expired approvals; retry only within limits.
4. Return next ready tasks and explicit blockers.

## Output
Return the task ID, artifact paths or proposal, evidence, acceptance status, risks and next action. Follow `AGENTS.md` and governance. Stop if authority is unclear; never claim unperformed verification.

## Rule-aware procedure
Read `governance/ENGINEERING_RULES.md` and `workflows/RULE_APPLICATION.md`. Apply the relevant rule IDs for this stage and assigned role, return evidence and justified N/A items, and preserve approval boundaries. No self-approval; do not claim unexecuted checks passed.
