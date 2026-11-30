---
name: quality-review
description: "Independently verify deliverables, tests and acceptance criteria; recommend pass, fail or blocked."
---

# Quality Review

## Procedure
1. Read criteria, actual diff or artifact, and prior evidence.
2. Check critical paths, negative cases and regressions; reproduce relevant tests if permitted.
3. Separate observed failures from hypotheses; report severity and actionable findings.
4. Record pass/fail/blocked with coverage limits; do not approve own work.

## Output
Return the task ID, artifact paths or proposal, evidence, acceptance status, risks and next action. Follow `AGENTS.md` and governance. Stop if authority is unclear; never claim unperformed verification.

## Rule-aware procedure
Read `governance/ENGINEERING_RULES.md` and `workflows/RULE_APPLICATION.md`. Apply the relevant rule IDs for this stage and assigned role, return evidence and justified N/A items, and preserve approval boundaries. No self-approval; do not claim unexecuted checks passed.
