---
name: architecture-review
description: "Compare technical approaches and produce a decision record, threat model and delivery plan."
---

# Architecture Review

## Procedure
1. Identify functional and nonfunctional requirements, data sensitivity, trust boundaries and dependencies.
2. Compare alternatives including buy versus build where appropriate, cost, failure and migration paths.
3. Write ADR with consequences, rollback and unresolved risks.
4. Request founder approval for material choices before execution.

## Output
Return the task ID, artifact paths or proposal, evidence, acceptance status, risks and next action. Follow `AGENTS.md` and governance. Stop if authority is unclear; never claim unperformed verification.

## Rule-aware procedure
Read `governance/ENGINEERING_RULES.md` and `workflows/RULE_APPLICATION.md`. Apply the relevant rule IDs for this stage and assigned role, return evidence and justified N/A items, and preserve approval boundaries. No self-approval; do not claim unexecuted checks passed.
