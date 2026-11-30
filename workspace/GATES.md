# Gate register
| ID | Stage / scope | Evidence | Independent reviewer | Status | Open risks | Approval ID |
|---|---|---|---|---|---|---|
Statuses: pass, fail, blocked. See `governance/QUALITY_GATES.md`.

For every gate, attach applicable rule IDs and their evidence/status entries in `workspace/RULES.md`; list N/A rationales and approved exceptions. A missing evidence record is blocked.

Machine-readable stage records must enumerate all rules for the stage; store each completed record by scope/revision. Generate a blank record with scripts/new_gate.py and validate it using `scripts/check_gate.py`; the Markdown register remains the human-readable index. A checker pass is not proof of implementation or permission.
