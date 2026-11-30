# AI Startup Organisation — v0.4
A Markdown-first, Git-backed virtual startup team. You are the founder. The default chat persona is Chief of Staff, coordinating seven departments and 32 department lead/specialist roles on demand. Native adapters are included for Codex, Claude Code and Cursor; any other host can read `AGENTS.md` and use sequential role prompts (not independent agents).

## Quick start
1. Extract this package to a new project folder. Review `AGENTS.md`, `governance/PERMISSIONS.md`, and the host-specific hidden directories before trusting the project. Keep production credentials out of the session.
2. Run `git init` for a new project, then open the folder in Codex, Claude Code or Cursor. Existing projects: merge instructions and configuration manually, rather than overwriting existing files. Do not blindly replace `.codex/config.toml` or `CLAUDE.md`.
3. Start a chat: “I have an idea for [product]. Act as Chief of Staff. Recommend a mode, activate the relevant teams, and start discovery. Ask me only for material decisions.”
4. Try “Call a meeting with the CTO and design director”, “Ask the security engineer to review this architecture”, “Give me a status report”, or “Switch to rapid prototype mode”. These are natural-language requests, not registered CLI commands.

## Architecture
- `AGENTS.md`: default orchestration contract; `CLAUDE.md` and `.cursor/rules/` provide entry points for other hosts.
- `agents/`: canonical Chief of Staff, department roster and role definitions.
- `governance/`: approval policy, operating model and quality gates.
- `workflows/`: lifecycle, orchestration and meetings.
- `.agents/skills/`: canonical reusable skill procedures; generated copies for Claude Code and Cursor (do not edit those copies).
- `workspace/`: project, task, decision, approval, risk and gate registers; persist one product per Git repository.
- `.codex/agents/`, `.claude/agents/`, `.cursor/agents/`: generated native subagents; no model pinned, so host defaults apply.
- `scripts/build_adapters.py`: regenerate from canonical files; `scripts/validate.py`: static validation (Python 3.11+, standard library only).
- `docs/SMOKE_TESTS.md`: live host acceptance tests; `docs/REVIEW.md`: review findings; `docs/REFERENCES.md`: source documentation.

## Maintenance
Run `python scripts/build_adapters.py` after role or skill changes, then `python scripts/validate.py`. Review Git diff. The generated files contain role prompts, not a standalone autonomous runtime. Concurrency defaults to four; only Codex receives the native configuration cap. Other hosts follow the prompt policy unless you configure a verified native limit. No API keys, MCP servers, external packages or paid services are installed. Actual runtime permissions are host-specific, not enforced by Markdown. Run the smoke tests before relying on the organisation for real work.

## Changes in v0.2
- Deterministic task planning: `workspace/PLAN.json`, `workflows/TASK_PLANNING.md` and `scripts/check_plan.py`. Run `python scripts/check_plan.py workspace/PLAN.json` before dispatch.
- Role routing and minimum-team selection: `workflows/ROLE_ROUTING.md`.
- Runtime security preflight and reviewer capability reductions: `governance/RUNTIME_SECURITY.md` and `workspace/RUNTIME.md`.
- Run `python -m unittest discover -s tests -v` for automated task-plan regression tests; see `examples/booking-app-plan.json` for an illustrative plan.
- See `docs/REVIEW_V02.md` for the second audit and remaining limitations.

## v0.3 — founder engineering playbook
`governance/ENGINEERING_RULES.md` is the readable standards catalogue; `governance/ENGINEERING_RULES.json` is its structured source. `workflows/RULE_APPLICATION.md` maps all rules to stages and `workspace/RULES.md` records evidence. Role prompts and host adapters include responsibilities. Run `python scripts/validate_rules.py` in addition to the existing validator and plan tests. This package defines policies and procedures, not a provisioned application or deployed CI pipeline.

## v0.4 — audit and evidence enforcement
- Read `docs/REVIEW_V04.md` for the gap list, fixes and residual risks.
- Task plan records now require stage, canonical rule IDs, remote resources, revision and independent actor review on closure. See `workflows/TASK_PLANNING.md`.
- Create a blank stage record using `python scripts/new_gate.py Build workspace/gates/build.json --scope product --revision <tested-revision>` (replace the placeholder with the actual revision). Fill it with actual evidence, then run `python scripts/check_gate.py workspace/gates/build.json`. Blank records intentionally fail.
- Apply `workflows/TECHNICAL_HANDOFFS.md` for per-team implementation artifacts, product CI and operational runbooks.
- Production secrets require an independently controlled operations path; this package does not configure one.
- Run `python scripts/build_adapters.py --check`, `python scripts/validate.py`, `python scripts/validate_rules.py`, `python scripts/check_plan.py workspace/PLAN.json`, and `python -m unittest discover -s tests -v`. These are static framework tests, not live product tests.
