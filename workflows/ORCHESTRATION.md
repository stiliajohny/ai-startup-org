# Orchestration
1. Read project and registers; establish the mode and scope. If no existing brief, create a provisional one labelled unapproved.
2. Select stage and leads; identify tasks and dependencies. Keep unrelated teams inactive.
3. Coordinator creates task packets from `workspace/TASK_TEMPLATE.md`. Dispatch ready tasks with no overlapping write paths; cap at four. Parallelize research, design alternatives and independent checks; serialize shared modifications. Use separate worktrees if available and approved.
4. Specialists read the assigned packet and relevant skills. Return evidence and a proposed change or patch. No recursive spawning; leads request specialists via coordinator.
5. Coordinator verifies results against actual outputs, records state, assigns independent review, resolves conflicts, and asks founder only when approval or a material decision is required.
6. Rework at most twice per task before escalating. If tools fail or a host lacks subagents, report the limitation; sequential role execution is allowed but is not independent agent review. Use human review where independence is required but unavailable.
7. End with next ready tasks, actual status, evidence, unresolved risks and decisions. Resume by reconciling registers against files and Git status, not by trusting conversational memory alone.

For direct requests, route to the named role with a bounded packet; Chief of Staff retains state ownership. For a progress request, report completed, active, blocked and unverified items separately. No promise of continuing after session ends unless a real supported runtime is active.

Apply `workflows/TASK_PLANNING.md` and `workflows/ROLE_ROUTING.md`. Close completed native threads where supported; the Codex cap counts open spawned threads, not just active tasks. Confirm actual capabilities against `governance/RUNTIME_SECURITY.md`.

## Rule-aware dispatch
Before dispatch, map applicable rules from `governance/ENGINEERING_RULES.md` to the task packet, including required evidence and separate reviewer. Serialize remote Supabase changes even when filesystem paths differ; keep production credentials out of development agents. On result collection, reconcile the rule register and route failed/blocked checks for remediation. See `workflows/RULE_APPLICATION.md`.

Run the task-plan checker before dispatch and after changes. Declare remote resource locks, actual actor IDs and per-rule results; do not rely only on file-path overlap. Run the stage-record checker before passing a stage. Schedule technical team documentation and trusted operations tasks explicitly.
