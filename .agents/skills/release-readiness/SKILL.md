---
name: release-readiness
description: "Prepare a deployment or public launch decision with rollback, monitoring and approval gates."
---

# Release Readiness

## Procedure
1. Confirm intended environment, change set, approvals and artifact versions.
2. Check independent QA/security evidence, migration plan, recovery and monitoring.
3. Provide release sequence and rollback triggers; keep production execution gated.
4. Record actual deployment result only if authorized and verified.

## Output
Return the task ID, artifact paths or proposal, evidence, acceptance status, risks and next action. Follow `AGENTS.md` and governance. Stop if authority is unclear; never claim unperformed verification.

## Rule-aware procedure
Read `governance/ENGINEERING_RULES.md` and `workflows/RULE_APPLICATION.md`. Apply the relevant rule IDs for this stage and assigned role, return evidence and justified N/A items, and preserve approval boundaries. No self-approval; do not claim unexecuted checks passed.

Check the complete stage evidence record using scripts/check_gate.py and the product's real CI contract. Require a trusted operations path for production credentials and explicit founder approval for releases/OTA. Check post-deployment results and rollback readiness; evidence fields alone do not prove authorization.
