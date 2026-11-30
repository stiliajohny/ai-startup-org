# v0.4 audit: missing or incomplete items in v0.3

Compared the original package, v0.3 rule catalogue and available founder discussion. Most chosen technologies were already recorded. The gaps below concern explicit requirements, enforceable evidence declarations and operational safety. This is a framework maintenance review, not an independent live product/security audit.

| Gap | Correction |
|---|---|
| Versioned Swagger/OpenAPI UI and explicit client/server compatibility were under-specified | ARC-03 specifies versioned REST and Swagger UI, deprecation and compatibility evidence. |
| Individual technical team files and stack inventory were not a required deliverable | ARC-01 and DOC-03 require per-team technical records; technical handoffs and a blank team template added. |
| Rule IDs and stage applicability were advisory in task plan | GOV-05 requires stage, known IDs, universal GOV IDs, results and current revision; check_plan.py validates these. |
| No deterministic full-stage evidence checker | check_gate.py checks complete stage rule inventory, justified N/A, owner, independent actor, revision and approval reference. new_gate.py generates blocked-only records. |
| Distinct role labels could disguise self-review | Task and per-rule review require separate actor identifiers; actual host evidence still requires verification. |
| Parallel database mutations could occur despite disjoint paths | DAT-09 and task checker require declared remote read/write resources and reject conflicts involving a writer. Coordinator must verify canonical project identity. |
| Supabase setup commands and scope safety were too implicit | DAT-09 requires a concrete product-specific README, target/migration history check, safe seed and isolated validation. |
| Free private GitHub repo with editable workflows could expose production credentials through CI | CIC-07 requires separate trusted operations repo/runner with restricted writers and secrets; applies to scheduled backups and production promotion. |
| Logical export could be mistaken for full Supabase project backup | OPS-05 requires schema/auth coverage verification, separate objects/manifest, checksums, secure configuration recovery, isolation and measured recovery; no PITR claim. |
| CI tests, accessibility and release evidence were rules but not a reusable handoff | QA-05 specifies a provider-neutral check contract, separate PR/MR and deployment evidence and deliberate failure testing. Technical handoff describes implementation. |
| Example plan wrote to protected framework tests directory | Example now places product code and tests under apps/web, preserving framework integrity. |
| No usable template for filling stage record | new_gate.py generates complete stage inventory with blocked statuses and refuses overwrite. |

## Decisions and outstanding validation
- Preserve v0.3 choices and all five theme palettes; add six rules (64 total). Two remote Supabase environments remain the default; restore drills are isolated, not a third permanent paid project.
- Framework scripts validate declared data, not whether evidence is authentic, commands ran, an agent is independent, remote locks are complete, or an approval is genuine. They are not security controls. Product CI configuration, actual backups, and host permission enforcement must be implemented and tested per product.
- No credentials, services, repositories or paid resources created. The founder must establish the trusted operations path before any production automation. Static regression tests do not establish live application or WCAG compliance.
- Earlier details not preserved verbatim in the available records cannot be independently reconstructed; the decision matrix is an auditable representation of the available transcript and recovered decisions.
