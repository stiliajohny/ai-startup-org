import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from new_gate import new_gate
from check_gate import RULES,STAGES,check_gate
class NewGateTests(unittest.TestCase):
    def test_all_stages_blocked_and_complete(self):
        for stage in STAGES:
            r=new_gate(stage,'fixture','fixture-revision')
            self.assertEqual(set(r['rules']),{i for i,v in RULES.items() if stage in v['stages']})
            self.assertTrue(check_gate(r))
            self.assertTrue(all(x['status']=='blocked' and not x['evidence'] for x in r['rules'].values()))
    def test_launch_no_assumed_approval(self):
        r=new_gate('Launch','fixture','fixture-revision')
        self.assertIsNone(r['production_or_public']);self.assertFalse(r['approval_ref'])
