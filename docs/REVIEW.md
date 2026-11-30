# Release review — v0.1
Reviewed the core draft and each of the 32 department lead/specialist definitions against responsibilities, deliverables, authority and evidence requirements. Added role-specific quality gates and 13 reusable skills. The root Chief of Staff remains the single writer for shared registers; a delegated Chief of Staff advises only. The role catalog contains seven departmental leads and 25 other specialists, plus the Chief of Staff.

| Finding | Resolution |
|---|---|
| Permissions described as if enforced by agents | Separated behavioural approval policy from host permissions; no production credentials by default |
| Unbounded delegation and shared-file collisions | Four-agent policy, no recursive spawning, disjoint write ownership, bounded retries and recovery |
| Role prompts lacked role-specific completion tests | Added explicit checks to every department lead and specialist |
| No consistent decision/review evidence | Added task packets, approvals, risks, gates, independent review and meeting workflow |
| Platform duplication and configuration drift | Generated adapters from one canonical role/skill library, deterministic check mode |
| No installation/validation instructions | Added project-scoped quick start, static validator and live smoke-test scenarios |
| Outdated Codex concurrency key | Used `max_concurrent_threads_per_session` from current documentation |

## Remaining limitations
No actual Codex, Claude Code or Cursor runtime is installed in the packaging environment. Static validation cannot prove agent discovery, real delegation, permission enforcement, or the quality of generated product work. Run `docs/SMOKE_TESTS.md` on the intended host before production reliance. Four concurrent agents is a chosen conservative default; only Codex has a configured native cap. Other hosts receive behavioural guidance, not a hard cap. No persistent scheduler, separate runtime, MCP credentials or external services are provisioned. This is an instruction pack, not a guarantee of fully autonomous delivery. No external prompts copied.

## Validation
Run `python scripts/build_adapters.py --check` and `python scripts/validate.py` from the repository root. The validator checks role coverage, TOML syntax, generated-file equality, the generated Markdown metadata subset, canonical required sections, selected references and Codex concurrency configuration. It does not validate all possible host-specific schema constraints or actual behavior.
