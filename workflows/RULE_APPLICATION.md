# Rule application workflow

Read `governance/ENGINEERING_RULES.md`. At stage entry select applicable rules, assign an owner and independent reviewer, add evidence requirements to task packets. At exit check actual artifacts, commands, outcomes and revision; record results in `workspace/RULES.md` and `workspace/GATES.md`. Unimplemented optional features are N/A with rationale, not silent omissions. Review-only roles must not execute tests. Re-evaluate on every relevant change. No production promotion until all applicable required checks pass and founder has approved the exact revision.

## Stage-to-rule index

### Discovery
GOV-01, GOV-02, GOV-03, GOV-04, COST-01, COST-02, GOV-05

### Feasibility
GOV-01, GOV-02, GOV-03, GOV-04, ARC-01, ARC-02, ARC-03, ARC-04, ARC-05, ARC-06, ARC-07, DAT-05, DAT-06, DAT-07, DAT-08, INF-01, INF-02, INF-03, INF-04, INF-05, INF-06, INF-07, INT-03, INT-04, INT-05, INT-07, SEC-01, OPS-01, OPS-02, OPS-03, OPS-04, COST-01, COST-02, GOV-05, DAT-09

### Definition
GOV-01, GOV-02, GOV-03, GOV-04, ARC-01, ARC-02, ARC-03, ARC-04, ARC-05, ARC-06, ARC-07, DES-01, DES-02, DES-03, DES-04, DAT-08, INF-02, INT-01, INT-02, INT-03, INT-04, INT-05, INT-06, INT-07, CIC-06, SEC-01, QA-01, QA-02, QA-03, QA-04, COST-01, COST-02, DOC-01, DOC-02, GOV-05, DOC-03

### Architecture
GOV-01, GOV-02, GOV-03, GOV-04, ARC-01, ARC-02, ARC-03, ARC-04, ARC-05, ARC-06, ARC-07, DES-01, DES-02, DES-03, DES-04, DAT-01, DAT-02, DAT-03, DAT-04, DAT-05, DAT-06, DAT-07, DAT-08, INF-01, INF-02, INF-03, INF-04, INF-05, INF-06, INF-07, INT-01, INT-02, INT-03, INT-04, INT-05, INT-06, INT-07, CIC-01, CIC-02, CIC-03, CIC-04, CIC-05, CIC-06, SEC-01, SEC-02, SEC-03, OPS-01, OPS-02, OPS-03, OPS-04, COST-01, COST-02, DOC-01, DOC-02, GOV-05, DAT-09, CIC-07, OPS-05, DOC-03, QA-05

### Build
GOV-01, GOV-02, GOV-03, GOV-04, ARC-01, ARC-02, ARC-03, ARC-04, ARC-05, ARC-06, ARC-07, DES-01, DES-02, DES-03, DES-04, DAT-01, DAT-02, DAT-03, DAT-04, DAT-05, DAT-06, DAT-07, DAT-08, INF-01, INF-02, INF-03, INF-04, INF-05, INF-06, INF-07, INT-01, INT-02, INT-03, INT-04, INT-05, INT-06, INT-07, CIC-01, CIC-02, CIC-03, CIC-04, CIC-05, CIC-06, SEC-01, SEC-02, SEC-03, QA-01, QA-02, QA-03, QA-04, OPS-01, OPS-02, OPS-03, OPS-04, COST-01, COST-02, DOC-01, DOC-02, GOV-05, DAT-09, CIC-07, OPS-05, DOC-03, QA-05

### Validation
GOV-01, GOV-02, GOV-03, GOV-04, ARC-01, ARC-02, ARC-03, ARC-04, ARC-05, ARC-06, ARC-07, DES-01, DES-02, DES-03, DES-04, DAT-01, DAT-02, DAT-03, DAT-04, DAT-05, DAT-06, DAT-07, DAT-08, INF-01, INF-02, INF-03, INF-04, INF-05, INF-06, INF-07, INT-01, INT-02, INT-03, INT-04, INT-05, INT-06, INT-07, CIC-01, CIC-02, CIC-03, CIC-04, CIC-05, CIC-06, SEC-01, SEC-02, SEC-03, QA-01, QA-02, QA-03, QA-04, OPS-01, OPS-02, OPS-03, OPS-04, COST-01, COST-02, DOC-01, DOC-02, GOV-05, DAT-09, CIC-07, OPS-05, DOC-03, QA-05

### Launch
GOV-01, GOV-02, GOV-03, GOV-04, ARC-01, ARC-02, ARC-03, ARC-04, ARC-05, ARC-06, ARC-07, DES-01, DES-02, DES-03, DES-04, DAT-01, DAT-02, DAT-03, DAT-04, DAT-05, DAT-06, DAT-07, DAT-08, INF-01, INF-02, INF-03, INF-04, INF-05, INF-06, INF-07, INT-01, INT-02, INT-03, INT-04, INT-05, INT-06, INT-07, CIC-01, CIC-02, CIC-03, CIC-04, CIC-05, CIC-06, SEC-01, SEC-02, SEC-03, QA-01, QA-02, QA-03, QA-04, OPS-01, OPS-02, OPS-03, OPS-04, COST-01, COST-02, DOC-01, DOC-02, GOV-05, DAT-09, CIC-07, OPS-05, DOC-03, QA-05

### Operate
GOV-01, GOV-02, GOV-03, GOV-04, ARC-01, ARC-02, ARC-03, ARC-04, ARC-05, ARC-06, ARC-07, DES-01, DES-02, DES-03, DES-04, DAT-01, DAT-02, DAT-03, DAT-04, DAT-05, DAT-06, DAT-07, DAT-08, INF-01, INF-02, INF-03, INF-04, INF-05, INF-06, INF-07, INT-01, INT-02, INT-03, INT-04, INT-05, INT-06, INT-07, CIC-01, CIC-02, CIC-03, CIC-04, CIC-05, CIC-06, SEC-01, SEC-02, SEC-03, QA-01, QA-02, QA-03, OPS-01, OPS-02, OPS-03, OPS-04, COST-01, COST-02, DOC-01, DOC-02, GOV-05, DAT-09, CIC-07, OPS-05, DOC-03, QA-05

## Operational checkpoints
- Architecture: choose defaults, justify alternatives, verify managed/free-tier feasibility, document portability and cost.
- Build: attach applicable rule IDs, coordinate shared database, test changes, collect actual evidence.
- PR/MR: lint/type, applicable unit/integration/E2E/contracts, scans, accessibility and performance; independent review.
- Deploy: check exact tested revision, accessibility and performance, backup/migration readiness, approval before production (including OTA), smoke test and rollback readiness.
- Operate: verify alerts, backup and restore evidence, incident readiness, cost limits and ongoing risks.

Before passing a stage, run `python scripts/check_gate.py workspace/gates/build.json` on the completed record (generate a blank scoped record using scripts/new_gate.py, then populate actual results). A passing declaration requires every stage-mapped rule and independent review. A stage cannot pass with failed, blocked or missing results. Preserve prior gate records by revision; do not overwrite historical evidence. Use the trusted operations path for production backup and release credentials (CIC-07).
