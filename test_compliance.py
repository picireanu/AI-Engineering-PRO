import unittest
from compliance import assess
class ComplianceTests(unittest.TestCase):
    def setUp(self):
        self.rule=dict(id="demo",source="Synthetic test only",edition="1",clause="A",parameter="upstand",unit="mm",operator="max",limit=6,project_id="demo",approved=True)
        self.obs=dict(project_id="demo",parameter="upstand",unit="m",value="0.006")
    def test_boundary(self): self.assertEqual(assess(self.rule,self.obs)["status"],"PASS")
    def test_fail(self):
        self.obs["value"]="0.006001"
        self.assertEqual(assess(self.rule,self.obs)["status"],"FAIL")
    def test_unapproved(self):
        self.rule["approved"]=False
        self.assertEqual(assess(self.rule,self.obs)["status"],"NOT ASSESSED")
    def test_units(self):
        self.obs["unit"]="%"
        self.assertEqual(assess(self.rule,self.obs)["status"],"NOT ASSESSED")
    def test_project(self):
        self.obs["project_id"]="other"
        self.assertEqual(assess(self.rule,self.obs)["status"],"NOT ASSESSED")
    def test_nan(self):
        self.obs["value"]="NaN"
        self.assertEqual(assess(self.rule,self.obs)["status"],"NOT ASSESSED")
