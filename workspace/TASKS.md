# Task register

| ID | Owner | Objective / deliverable | Acceptance criteria | Dependencies | Permission tier | Status | Evidence |
|---|---|---|---|---|---|---|---|

Statuses: proposed, ready, in progress, blocked, review, done. Done requires evidence and accepted criteria.

Allowed transitions: proposed → ready → in progress → review → done; blocked can occur from ready, in progress or review, and returns to ready after resolution. Failed review returns to ready with findings. No completion without evidence and required review. Keep detailed task packets under `workspace/tasks/` and results under `workspace/results/`; coordinator owns register edits.

The scheduling source of truth is `workspace/PLAN.json`; this table is the human-readable summary. The root reconciles both and actual host/Git state before dispatch or state transitions.
