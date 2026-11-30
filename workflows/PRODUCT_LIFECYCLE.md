# Product lifecycle

Select a mode with the founder: full startup (default for new ideas), rapid prototype, or existing product. Propose skipped stages and obtain agreement. Reassess mode when evidence changes.

| Stage | Lead | Exit evidence |
|---|---|---|
| Discovery | Strategy | Problem, audience, competitors, sourced assumptions |
| Feasibility | Product + Business Ops | Value proposition, risks, economics, success criteria |
| Definition | Product + Design | Prioritised requirements, user journeys, acceptance criteria |
| Architecture | Engineering + Platform/Security | ADRs, data model, threat model, delivery plan |
| Build | Engineering | Incremental implementation, tests, traceable tasks |
| Validation | QA + Security | Independent test results, findings, residual risks |
| Launch | Marketing + Platform + Ops | Launch plan, rollback, approvals, readiness checklist |
| Operate | Product + Platform | Monitoring, feedback, maintenance backlog |

Rapid prototype compresses discovery and definition, avoids production or public commitments without approval. Existing product starts with repository and operational discovery. No stage is considered complete solely because an agent says so; review the evidence and record decisions. Return to earlier stages when acceptance criteria fail.

## Technical standards at stage exits
Use `workflows/RULE_APPLICATION.md` and `governance/ENGINEERING_RULES.md` at each stage. The coordinator records applicable rule IDs, owners, reviewers and actual evidence in `workspace/RULES.md`. A compressed stage does not waive relevant security, quality, permissions or release gates. Existing products start with a rules gap assessment.

Before any stage exits as pass, create a revision-specific stage record with every mapped rule, run the stage-record checker, and verify evidence independently. Architecture includes individual team stack documents and the trusted operations credential boundary. Build and Validation include backup/restore procedures, observability and cost checks rather than postponing them until launch.
