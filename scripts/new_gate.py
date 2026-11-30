"""Generate an unverified stage evidence record; never writes a passing result."""
import argparse
import json
from pathlib import Path
from check_gate import RULES, STAGES

def new_gate(stage, scope, revision):
    return {'stage':stage,'scope':scope,'revision':revision,'reviewer_actor':'', 'status':'blocked',
            **({'production_or_public':None,'approval_ref':''} if stage=='Launch' else {}),
            'rules':{i:{'status':'blocked','evidence':'','revision':revision,'actor':'','reviewer_actor':'','owner_role':'','rationale':''}
                     for i,r in RULES.items() if stage in r['stages']}}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('stage',choices=sorted(STAGES));p.add_argument('output',type=Path);p.add_argument('--scope',required=True);p.add_argument('--revision',required=True);a=p.parse_args()
    if not a.scope.strip() or not a.revision.strip():p.error('scope and revision cannot be blank')
    a.output.parent.mkdir(parents=True,exist_ok=True)
    try:
        with a.output.open('x') as f: json.dump(new_gate(a.stage,a.scope,a.revision),f,indent=2);f.write('\n')
    except FileExistsError:p.error('refusing to overwrite existing evidence')
    print('Created BLOCKED evidence record; complete with actual evidence before checking.')
if __name__=='__main__':main()
