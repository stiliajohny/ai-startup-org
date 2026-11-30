from pathlib import Path
import re, tomllib, json, subprocess, sys
from build_adapters import ROOT, expected, REVIEW_ONLY
errors=[]
def require(ok,msg):
    if not ok: errors.append(msg)
roles={p.stem for p in (ROOT/'agents/roles').glob('*.md')}|{'chief-of-staff'}
for host,ext in [('codex','toml'),('claude','md'),('cursor','md')]:
    files=list((ROOT/f'.{host}/agents').glob('*.'+ext))
    require({p.stem for p in files}==roles,host+' role coverage')
    for p in files:
        if host=='codex':
            d=tomllib.loads(p.read_text()); require(d.get('name')==p.stem and all(d.get(k) for k in ['description','developer_instructions']),str(p))
        else:
            m=re.match(r'^---\nname: (.+)\ndescription: (.+)\n(?:tools: Read, Grep, Glob\n|readonly: true\n)?---\n',p.read_text()); require(m and m.group(1)==p.stem and bool(json.loads(m.group(2))),str(p))
for name in REVIEW_ONLY:
    d=tomllib.loads((ROOT/f'.codex/agents/{name}.toml').read_text()); require(all(d.get('features',{}).get(k) is False for k in ['shell_tool','apps','plugins','request_permissions_tool']),name+' Codex restrictions')
    require('tools: Read, Grep, Glob\n' in (ROOT/f'.claude/agents/{name}.md').read_text(),name+' Claude restrictions')
    require('readonly: true\n' in (ROOT/f'.cursor/agents/{name}.md').read_text(),name+' Cursor restrictions')
for p,s in expected(): require(p.is_file() and p.read_text()==s,'stale: '+str(p))
for p in (ROOT/'agents/roles').glob('*.md'):
    for section in ['Mission','Inputs','Deliverables','Execution','Authority and handoff','Role-specific quality gate']:
        require('## '+section+'\n' in p.read_text(),p.name+' missing '+section)
for p in (ROOT/'.agents/skills').glob('*/SKILL.md'):
    m=re.match(r'^---\nname: (.+)\ndescription: (.+)\n---\n',p.read_text()); require(m and m.group(1)==p.parent.name and bool(json.loads(m.group(2))),str(p))
for p in [ROOT/'AGENTS.md',ROOT/'README.md',*ROOT.glob('agents/**/*.md'),*ROOT.glob('governance/*.md'),*ROOT.glob('workflows/*.md')]:
    for link in re.findall(r'\]\(([^)]+\.md)\)',p.read_text()):
        if '://' not in link: require((p.parent/link).is_file(),f'{p.name} broken link {link}')
    for link in re.findall(r'`([^`\n]+\.md)`',p.read_text()):
        if '/' in link and not link.startswith('.') and not (ROOT/link).exists() and not (p.parent/link).exists(): errors.append(f'{p.name} missing path {link}')
require(tomllib.loads((ROOT/'.codex/config.toml').read_text())['agents']['max_concurrent_threads_per_session']==4,'Codex concurrency')
if errors: raise SystemExit('\n'.join(errors))
print(f'PASS: {len(roles)} roles on each of 3 hosts; {len(list((ROOT/".agents/skills").glob("*/SKILL.md")))} canonical skills; adapter parity, required sections, references, concurrency.')
