"""Check canonical rule coverage and integration; does not certify product compliance."""
import json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
STAGES={'Discovery','Feasibility','Definition','Architecture','Build','Validation','Launch','Operate'}
ROLES={p.stem for p in (ROOT/'agents/roles').glob('*.md')}|{'chief-of-staff'}
rules=json.loads((ROOT/'governance/ENGINEERING_RULES.json').read_text())['rules']
ids=[r['id'] for r in rules]; known=set(ids)
assert len(ids)==len(known) and all(re.fullmatch(r'[A-Z]+-\d{2}',i) for i in ids)
md=(ROOT/'governance/ENGINEERING_RULES.md').read_text()
workflow=(ROOT/'workflows/RULE_APPLICATION.md').read_text()
for r in rules:
    assert all(r[k] for k in ('title','rule','evidence','stages','owners')),r['id']
    assert set(r['stages'])<=STAGES and set(r['owners'])<=ROLES,r['id']
    assert f'## {r["id"]} — {r["title"]}' in md and r['rule'] in md and r['evidence'] in md,r['id']
    for owner in r['owners']:
        p=ROOT/'agents/roles'/f'{owner}.md'
        if owner!='chief-of-staff': assert r['id'] in p.read_text(),(r['id'],owner)
for stage in STAGES:
    block=workflow.split(f'### {stage}\n',1)[1].split('\n',1)[0]
    assert set(block.split(', '))=={r['id'] for r in rules if stage in r['stages']},stage
coverage=(ROOT/'docs/DECISION_TRACEABILITY.md').read_text()
assert set(re.findall(r'\b[A-Z]+-\d{2}\b',coverage))==known,'Decision matrix coverage differs from catalogue'
for p in ['AGENTS.md','agents/CHIEF_OF_STAFF.md','workflows/PRODUCT_LIFECYCLE.md','workflows/ORCHESTRATION.md','workflows/TASK_PLANNING.md','governance/QUALITY_GATES.md','governance/PERMISSIONS.md']:
    assert 'ENGINEERING_RULES.md' in (ROOT/p).read_text(),p
for p in list((ROOT/'agents/roles').glob('*.md'))+list((ROOT/'.agents/skills').glob('*/SKILL.md')):
    assert 'ENGINEERING_RULES.md' in p.read_text(),p
pal=json.loads((ROOT/'governance/THEME_PRESETS.json').read_text())
assert pal['default']=='Graphite' and set(pal['presets'])=={'Graphite','Nordic','Indigo','Emerald','Warm Stone'}
for theme in pal['presets'].values():
    assert set(theme)=={'light','dark'}
    assert all(len(v)==5 and all(re.fullmatch('#[0-9A-Fa-f]{6}',c) for c in v) for v in theme.values())
print(f'PASS: {len(rules)} unique rules, {len(STAGES)} stage mappings, valid role owners, decision traceability, theme tokens and canonical integration.')
