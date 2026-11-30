import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from check_gate import check_gate,RULES

def gate(stage='Build'):
    return {'stage':stage,'scope':'fixture only','revision':'fixture-rev','reviewer_actor':'reviewer','status':'pass','rules':{i:{'status':'pass','evidence':'fixture only','revision':'fixture-rev','actor':'implementer','reviewer_actor':'reviewer','owner_role':r['owners'][0]} for i,r in RULES.items() if stage in r['stages']}}
class GateTests(unittest.TestCase):
    def test_complete(self): self.assertEqual(check_gate(gate()),[])
    def test_missing(self):
        x=gate();x['rules'].pop('QA-05');self.assertTrue(check_gate(x))
    def test_fail(self):
        x=gate();x['rules']['QA-05']['status']='fail';self.assertTrue(check_gate(x))
    def test_blocked(self):
        x=gate();x['rules']['QA-05']['status']='blocked';self.assertTrue(check_gate(x))
    def test_unjustified_na(self):
        x=gate();x['rules']['QA-05']['status']='N/A';self.assertTrue(check_gate(x))
    def test_valid_na(self):
        x=gate();x['rules']['CIC-06'].update(status='N/A',rationale='No mobile application');self.assertEqual(check_gate(x),[])
    def test_universal_na(self):
        x=gate();x['rules']['GOV-05'].update(status='N/A',rationale='fixture');self.assertTrue(check_gate(x))
    def test_same_actor(self):
        x=gate();x['rules']['QA-05']['reviewer_actor']=' implementer ';self.assertTrue(check_gate(x))
    def test_stale(self):
        x=gate();x['rules']['QA-05']['revision']='old';self.assertTrue(check_gate(x))
    def test_wrong_owner(self):
        x=gate();x['rules']['QA-05']['owner_role']='marketing-director';self.assertTrue(check_gate(x))
    def test_launch_approval(self):
        x=gate('Launch');x['production_or_public']=True;self.assertTrue(check_gate(x));x['approval_ref']='fixture only';self.assertEqual(check_gate(x),[])
    def test_nonprod_launch(self):
        x=gate('Launch');x['production_or_public']=False;self.assertEqual(check_gate(x),[])
    def test_all_eight_stages(self):
        for stage in ['Discovery','Feasibility','Definition','Architecture','Build','Validation','Operate']:
            self.assertEqual(check_gate(gate(stage)),[],stage)
if __name__=='__main__': unittest.main()
