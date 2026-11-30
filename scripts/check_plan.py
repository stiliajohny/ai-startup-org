"""Validate a coordinator's declared task plan; not a sandbox or approval engine."""
import argparse
import json
import re
from pathlib import Path, PurePosixPath
from check_gate import RULES, STAGES, UNIVERSAL, nonblank, check_results

ROOT = Path(__file__).resolve().parents[1]
ROLES = {p.stem for p in (ROOT / 'agents/roles').glob('*.md')} | {'chief-of-staff'}
STATES = {'proposed', 'ready', 'in progress', 'blocked', 'review', 'done'}
TIERS = {'autonomous', 'controlled', 'founder approval'}
ACTIVE = {'in progress', 'review'}
PROTECTED = ('workspace', 'agents', 'governance', 'workflows', 'scripts', 'tests', 'examples', 'AGENTS.md', 'CLAUDE.md', '.agents', '.codex', '.claude', '.cursor', '.git')

def path_ok(p):
    return isinstance(p, str) and bool(p) and not any(c in p for c in '\\:*?[]\x00') and not p.startswith('/') and all(x not in ('', '.', '..') for x in p.split('/'))

def overlaps(a, b):
    a, b = PurePosixPath(a), PurePosixPath(b)
    return a == b or a in b.parents or b in a.parents

def check(plan):
    errors = []
    if not isinstance(plan, dict) or not isinstance(plan.get('tasks'), list):
        return ['plan must be an object containing a tasks list']
    tasks = {}
    for t in plan['tasks']:
        if not isinstance(t, dict) or not isinstance(t.get('id'), str) or not re.fullmatch(r'T-[0-9]+', t['id']):
            errors.append('task requires ID T-<digits>'); continue
        i = t['id']
        if i in tasks: errors.append(f'{i}: duplicate ID'); continue
        tasks[i] = t
        for key, allowed in [('role', ROLES), ('status', STATES), ('tier', TIERS)]:
            if not isinstance(t.get(key), str) or t[key] not in allowed: errors.append(f'{i}: invalid {key}')
        for key in ('objective', 'acceptance'):
            if not isinstance(t.get(key), str) or not t[key].strip(): errors.append(f'{i}: missing {key}')
        for key in ('depends_on', 'write_paths'):
            if not isinstance(t.get(key), list) or any(not isinstance(x,str) for x in t[key]): errors.append(f'{i}: {key} must be a list of strings')
        for p in t.get('write_paths', []) if isinstance(t.get('write_paths'), list) else []:
            if not path_ok(p): errors.append(f'{i}: unsafe write path {p!r}')
            elif any(overlaps(p, q) for q in PROTECTED): errors.append(f'{i}: protected path {p}')
        if t.get('role') in ('independent-reviewer','qa-director') and t.get('write_paths'): errors.append(f'{i}: review-only role has write scope')
        if t.get('status') in ('in progress','review','done') and t.get('tier') in ('controlled','founder approval') and not t.get('approval_ref'): errors.append(f'{i}: missing approval reference (not proof of authorization)')
        if t.get('status') == 'done' and not t.get('evidence'): errors.append(f'{i}: done without evidence')
        if t.get('status') == 'done':
            r = t.get('reviewer_role')
            if not isinstance(r,str) or r not in ROLES or r == t.get('role') or not t.get('review_evidence'): errors.append(f'{i}: missing independent review record')
        stage=t.get('stage')
        if not isinstance(stage,str) or stage not in STAGES: errors.append(f'{i}: invalid/missing lifecycle stage')
        rule_ids=t.get('rule_ids')
        if not isinstance(rule_ids,list) or any(not isinstance(x,str) for x in rule_ids):
            errors.append(f'{i}: rule_ids must be a list of canonical IDs')
        else:
            if len(set(rule_ids))!=len(rule_ids): errors.append(f'{i}: duplicate rule IDs')
            if not UNIVERSAL<=set(rule_ids): errors.append(f'{i}: missing universal GOV rules')
            if any(r not in RULES for r in rule_ids): errors.append(f'{i}: unknown rule ID')
            elif isinstance(stage,str) and stage in STAGES and any(stage not in RULES[r]['stages'] for r in rule_ids): errors.append(f'{i}: rule not mapped to task stage; split task or record it in the applicable stage')
            if t.get('status')=='done': errors.extend(f'{i}: {e}' for e in check_results(t.get('rule_results'),rule_ids,t.get('revision')))
        resources=t.get('resources')
        if not isinstance(resources,list): errors.append(f'{i}: resources must be a list (empty if none)')
        else:
            seen=set()
            for r in resources:
                if not isinstance(r,dict) or not isinstance(r.get('id'),str) or not re.fullmatch(r'[a-z0-9][a-z0-9:._/-]{1,127}',r['id']) or r.get('mode') not in ('read','write'):
                    errors.append(f'{i}: invalid resource lock; use canonical non-secret identifier and read/write mode'); continue
                if r['id'] in seen: errors.append(f'{i}: duplicate resource lock')
                seen.add(r['id'])
        if t.get('status')=='done':
            if not nonblank(t.get('revision')) or not all(nonblank(t.get(k)) for k in ('actor','reviewer_actor')) or str(t.get('actor','')).strip().casefold()==str(t.get('reviewer_actor','')).strip().casefold(): errors.append(f'{i}: missing revision or independent actual actor identities')
    if errors: return errors
    for i,t in tasks.items():
        for d in t['depends_on']:
            if d not in tasks: errors.append(f'{i}: unknown dependency {d}')
            elif t['status'] in ('ready','in progress','review','done') and tasks[d]['status'] != 'done': errors.append(f'{i}: dependency {d} is not done')
    # Kahn topological sort: no recursion, report cycles even for blocked tasks.
    remaining = {i:set(t['depends_on']) & tasks.keys() for i,t in tasks.items()}
    while remaining:
        free = {i for i,deps in remaining.items() if not deps}
        if not free: errors.append('dependency cycle: ' + ', '.join(sorted(remaining))); break
        remaining = {i:deps-free for i,deps in remaining.items() if i not in free}
    active = [t for t in tasks.values() if t['status'] in ACTIVE]
    if len(active)>4: errors.append('more than four active tasks')
    for j,a in enumerate(active):
        for b in active[j+1:]:
            if any(overlaps(p,q) for p in a['write_paths'] for q in b['write_paths']): errors.append(f"{a['id']} / {b['id']}: overlapping write scope")
            if any(x['id']==y['id'] and 'write' in (x['mode'],y['mode']) for x in a['resources'] for y in b['resources']): errors.append(f"{a['id']} / {b['id']}: conflicting remote resource lock")
    return errors

def main():
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument('plan',type=Path); args=parser.parse_args()
    try: errors=check(json.loads(args.plan.read_text()))
    except (OSError,ValueError) as exc: parser.exit(1, f'Invalid plan: {exc}\n')
    if errors: parser.exit(1, '\n'.join(errors)+'\n')
    print('PASS: declared task plan checks. No runtime activity or authorization verified.')
if __name__=='__main__': main()
