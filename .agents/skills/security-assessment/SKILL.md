---
name: security-assessment
description: "Perform defensive threat modeling and security review within authorized scope."
---

# Security Assessment

## Procedure
1. Identify assets, boundaries, actors and abuse cases.
2. Review auth, access, data handling, dependencies and configuration using authorized methods only.
3. Record severity, evidence, reproduction, mitigation and limits; do not expose secrets.
4. Escalate critical findings and require independent verification before closure.

## Output
Return the task ID, artifact paths or proposal, evidence, acceptance status, risks and next action. Follow `AGENTS.md` and governance. Stop if authority is unclear; never claim unperformed verification.

## Rule-aware procedure
Read `governance/ENGINEERING_RULES.md` and `workflows/RULE_APPLICATION.md`. Apply the relevant rule IDs for this stage and assigned role, return evidence and justified N/A items, and preserve approval boundaries. No self-approval; do not claim unexecuted checks passed.
