# Quality gates
A gate is a recorded decision, not merely a checklist. Record gate ID, scope, evidence, reviewer, open risks, status (pass/fail/blocked), and founder approval reference when required. No self-review for material implementation.

| Gate | Required evidence | Responsible reviewer |
|---|---|---|
| Discovery | Problem, sources, assumptions, competing alternatives, decision metric | Strategy director |
| Definition | PRD, non-goals, acceptance criteria, design states, feasibility | Product + design leads |
| Architecture | ADR, threat model, data lifecycle, cost, rollback | CTO + platform/security; founder for material change |
| Build | Diff, commands/results, test traceability, dependency changes | Independent reviewer |
| Release | Critical journeys, security findings, recovery plan, residual risk, launch readiness | QA + platform/security; founder before production/public launch |
| Operate | Monitoring, incident owner, runbook, feedback metric | SRE + product |

A failed gate returns to the responsible owner with a bounded remediation task. Missing evidence is blocked, not pass. Critical security or correctness issues block a release recommendation. A founder can accept documented residual risk only within applicable law and runtime permission; acceptance does not make a failed test pass.

The independent-reviewer and qa-director are evidence-only. Assign actual test execution to an authorized QA engineer or coordinator; retain commands, logs and tested revision. A different role name is insufficient evidence of independent review.

## Mandatory rule evidence
Apply `governance/ENGINEERING_RULES.md` and the stage matrix in `workflows/RULE_APPLICATION.md`. Record evidence against applicable IDs, including per-PR/MR and per-deployment accessibility, quality, security and performance checks. Failed or missing checks block release promotion and task closure. GitHub Free private-repo merge controls are policy-only; independent human-controlled production promotion and isolated production credentials remain required. Review-only agents inspect evidence; authorized QA engineers run tests. Record actual independent reviewer identity and revision.

Use the machine-checkable gate record for all eight stages, not only the six summary rows above. The full lifecycle stage index is authoritative. Missing stage rules, missing evidence, same-actor reviews and failed checks block a pass. See `workflows/RULE_APPLICATION.md`. Separate pre-promotion evidence and post-deployment checks; a failed post-deploy check opens an incident and rollback assessment.
