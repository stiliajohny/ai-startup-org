"""Check declared lifecycle evidence completeness, not its authenticity or permissions."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RULES = {r['id']: r for r in json.loads((ROOT/'governance/ENGINEERING_RULES.json').read_text())['rules']}
STAGES = {'Discovery','Feasibility','Definition','Architecture','Build','Validation','Launch','Operate'}
UNIVERSAL = {i for i in RULES if i.startswith('GOV-')}

def nonblank(v):
    return isinstance(v, str) and bool(v.strip())

def check_results(results, required, revision):
    """All declared rules need a passing or justified N/A result for this revision."""
    errors = []
    if not isinstance(results, dict):
        return ['rule results must be an object keyed by rule ID']
    if set(results) != set(required):
        errors.append(f'rule result coverage mismatch: missing {sorted(set(required)-set(results))}; extra {sorted(set(results)-set(required))}')
    for rid, entry in results.items():
        if rid not in RULES or not isinstance(entry, dict):
            errors.append(f'{rid}: invalid rule result'); continue
        status = entry.get('status')
        if status not in ('pass', 'N/A'):
            errors.append(f'{rid}: failing, blocked or invalid result')
        if status == 'N/A' and (rid in UNIVERSAL or not nonblank(entry.get('rationale'))):
            errors.append(f'{rid}: forbidden or unjustified N/A')
        if not nonblank(entry.get('evidence')):
            errors.append(f'{rid}: missing evidence or applicability reference')
        if entry.get('revision') != revision or not nonblank(revision):
            errors.append(f'{rid}: stale or missing revision')
        if not all(nonblank(entry.get(k)) for k in ('actor','reviewer_actor')) or str(entry.get('actor','')).strip().casefold() == str(entry.get('reviewer_actor','')).strip().casefold():
            errors.append(f'{rid}: missing or same-actor review')
        if entry.get('owner_role') not in RULES[rid]['owners']:
            errors.append(f'{rid}: owner is not a designated role')
    return errors

def check_gate(record):
    if not isinstance(record, dict): return ['gate record must be an object']
    stage = record.get('stage')
    if not isinstance(stage,str) or stage not in STAGES: return ['invalid lifecycle stage']
    errors=[]
    for key in ('scope','revision','reviewer_actor'):
        if not nonblank(record.get(key)): errors.append(f'missing {key}')
    if record.get('status') != 'pass': errors.append('only complete passing gate records can be validated for promotion')
    required={rid for rid,r in RULES.items() if stage in r['stages']}
    errors += check_results(record.get('rules'),required,record.get('revision'))
    if stage == 'Launch' and record.get('production_or_public') is not False and not nonblank(record.get('approval_ref')):
        errors.append('Launch requires founder approval reference unless explicitly non-production/non-public')
    if stage == 'Launch' and not isinstance(record.get('production_or_public'),bool): errors.append('Launch requires explicit production_or_public boolean')
    return errors

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('record',type=Path);args=parser.parse_args()
    try: errors=check_gate(json.loads(args.record.read_text()))
    except (OSError,ValueError) as exc: parser.exit(1,f'Invalid gate record: {exc}\n')
    if errors: parser.exit(1,'\n'.join(errors)+'\n')
    print('PASS: declared stage rule coverage and review fields; no actual evidence, identity, permission or approval verified.')
if __name__=='__main__': main()
