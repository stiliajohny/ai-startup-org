import copy
import json
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from check_plan import check
from check_gate import UNIVERSAL, RULES

def task(i=1,**kw):
    return dict(id=f'T-{i}',role='backend-engineer',objective='Implement',acceptance='Tests pass',depends_on=[],write_paths=[],tier='autonomous',status='proposed',stage='Build',rule_ids=sorted(UNIVERSAL),resources=[]) | kw

def completed(**kw):
    results={r:{'status':'pass','evidence':'test fixture','revision':'rev1','actor':'agent-a','reviewer_actor':'agent-b','owner_role':RULES[r]['owners'][0]} for r in UNIVERSAL}
    return task(status='done',write_paths=['src'],evidence='test log',reviewer_role='independent-reviewer',review_evidence='review',actor='agent-a',reviewer_actor='agent-b',revision='rev1',rule_results=results,**{}) | kw

class PlanTests(unittest.TestCase):
    def test_empty(self): self.assertEqual(check({'tasks':[]}),[])
    def test_example(self): self.assertEqual(check(json.loads((Path(__file__).resolve().parents[1]/'examples/booking-app-plan.json').read_text())),[])
    def test_duplicate(self): self.assertTrue(check({'tasks':[task(),task()]}))
    def test_unknown_role(self): self.assertTrue(check({'tasks':[task(role='ghost')]}))
    def test_missing_dependency(self): self.assertTrue(check({'tasks':[task(depends_on=['T-2'])]}))
    def test_cycle(self): self.assertTrue(check({'tasks':[task(depends_on=['T-2']),task(2,depends_on=['T-1'])]}))
    def test_not_ready(self): self.assertTrue(check({'tasks':[task(),task(2,depends_on=['T-1'],status='ready')]}))
    def test_overlap(self): self.assertTrue(check({'tasks':[task(status='in progress',write_paths=['src']),task(2,status='in progress',write_paths=['src/file'])]}))
    def test_disjoint(self): self.assertEqual(check({'tasks':[task(status='in progress',write_paths=['src/a']),task(2,status='in progress',write_paths=['src/b'])]}),[])
    def test_concurrency(self): self.assertTrue(check({'tasks':[task(i,status='in progress') for i in range(1,6)]}))
    def test_traversal(self): self.assertTrue(check({'tasks':[task(write_paths=['../secret'])]}))
    def test_protected(self): self.assertTrue(check({'tasks':[task(write_paths=['.codex/config.toml'])]}))
    def test_review_scope(self): self.assertTrue(check({'tasks':[task(role='independent-reviewer',write_paths=['src'])]}))
    def test_missing_approval(self): self.assertTrue(check({'tasks':[task(status='in progress',tier='controlled')]}))
    def test_missing_evidence(self): self.assertTrue(check({'tasks':[task(status='done')]}))
    def test_self_review(self): self.assertTrue(check({'tasks':[task(status='done',write_paths=['src'],evidence='test log',reviewer_role='backend-engineer',review_evidence='review')]}))
    def test_bad_types(self): self.assertTrue(check({'tasks':[task(status=[],write_paths=[{}])]}))
    def test_valid_done(self): self.assertEqual(check({'tasks':[completed()]}),[])
    def test_missing_rule_ids(self): self.assertTrue(check({'tasks':[task(rule_ids=[])]}))
    def test_unknown_rule(self): self.assertTrue(check({'tasks':[task(rule_ids=sorted(UNIVERSAL|{'NO-99'}))]}))
    def test_wrong_stage(self): self.assertTrue(check({'tasks':[task(stage='Discovery',rule_ids=sorted(UNIVERSAL|{'CIC-06'}))]}))
    def test_same_actual_actor(self): self.assertTrue(check({'tasks':[completed(reviewer_actor=' Agent-A ')]}))
    def test_missing_rule_evidence(self): self.assertTrue(check({'tasks':[completed(rule_results={})]}))
    def test_stale_revision(self): self.assertTrue(check({'tasks':[completed(revision='other')]}))
    def test_remote_write_conflict(self):
        a=task(status='in progress',write_paths=['src/a'],resources=[{'id':'supabase:dev-project','mode':'write'}]); b=task(2,status='in progress',write_paths=['src/b'],resources=[{'id':'supabase:dev-project','mode':'read'}]); self.assertTrue(any('remote resource' in e for e in check({'tasks':[a,b]})))
    def test_remote_read_sharing(self):
        lock=[{'id':'supabase:dev-project','mode':'read'}]; self.assertEqual(check({'tasks':[task(status='in progress',resources=lock),task(2,status='in progress',resources=lock)]}),[])
    def test_missing_resource_declaration(self): self.assertTrue(check({'tasks':[task(resources=None)]}))
    def test_read_only_done_requires_review(self): self.assertTrue(check({'tasks':[task(status='done',evidence='source')]}))

if __name__=='__main__': unittest.main()
