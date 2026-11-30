---
name: implementation
description: "Implement a bounded approved engineering task with reproducible checks."
---

# Implementation

## Procedure
1. Inspect repository rules, existing patterns, scope and dependency status.
2. Plan minimal changes; avoid conflicting writes and unauthorized dependencies.
3. Implement, run targeted checks, inspect diff and record actual outcomes.
4. Return artifact paths, failures and residual risk for independent review.

## Output
Return the task ID, artifact paths or proposal, evidence, acceptance status, risks and next action. Follow `AGENTS.md` and governance. Stop if authority is unclear; never claim unperformed verification.

## Rule-aware procedure
Read `governance/ENGINEERING_RULES.md` and `workflows/RULE_APPLICATION.md`. Apply the relevant rule IDs for this stage and assigned role, return evidence and justified N/A items, and preserve approval boundaries. No self-approval; do not claim unexecuted checks passed.

Read workflows/TECHNICAL_HANDOFFS.md; implement the product-specific checks, docs and migration safeguards for the assigned component. Report actual evidence by rule ID, revision, and resource identifier. Never change shared orchestration controls to bypass validation.
