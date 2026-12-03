import unittest
from cad_core import dispatch
class CoreTests(unittest.TestCase):
    def test_measure(self):
        r=dispatch({"tool":"geometry.line.measure","arguments":{"start":[0,0,0],"end":[3,4,12]}})
        self.assertEqual(r["length"],13)
        self.assertEqual(r["horizontal"],5)
    def test_discovery(self):
        self.assertEqual(dispatch({"tool":"tools.list"})["tools"][0]["access"],"read")
    def test_unknown(self):
        with self.assertRaises(ValueError): dispatch({"tool":"shell.execute"})
    def test_invalid(self):
        with self.assertRaises(ValueError): dispatch({"tool":"geometry.line.measure","arguments":{"start":[True,0,0],"end":[3,4,12]}})
