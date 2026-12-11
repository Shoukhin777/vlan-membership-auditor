# Created and owned by Shoukhin.
import unittest
from tool import audit
def p(mode="access",pvid=10,tagged=None,untagged=None,ident="p"):
    return dict(id=ident,mode=mode,pvid=pvid,tagged=[] if tagged is None else tagged,untagged=[10] if untagged is None else untagged)
def codes(port,vlans=None):
    return {x["code"] for x in audit([10,20] if vlans is None else vlans,[port])["findings"]}
class Tests(unittest.TestCase):
    def test_access(self):
        self.assertTrue(audit([10],[p()])["valid"])
    def test_trunk(self):
        self.assertEqual(codes(p("trunk",20,[10],[20])),set())
        self.assertEqual(codes(p("trunk",None,[10,20],[])),set())
    def test_conflicting_memberships(self):
        self.assertEqual(codes(p("trunk",10,[10],[10,20])),{"tagging_conflict","multiple_untagged_vlans"})
    def test_unknown(self):
        self.assertIn("undeclared_vlan",codes(p(),[20]))
    def test_native(self):
        self.assertIn("pvid_not_untagged",codes(p("trunk",20,[20],[10])))
        self.assertIn("missing_pvid",codes(p("trunk",None,[20],[10])))
    def test_access_errors(self):
        self.assertIn("access_tagged_membership",codes(p(tagged=[20])))
        self.assertIn("access_requires_one_untagged",codes(p(untagged=[])))
    def test_empty_trunk(self):
        self.assertEqual(codes(p("trunk",None,[],[])),{"empty_trunk"})
    def test_invalid(self):
        for ports in ([p(pvid=True)],[p(tagged=[20,20])],[p(),p()],[p(mode="hybrid")],[p(pvid=4095)]):
            with self.assertRaises(ValueError): audit([10,20],ports)
        with self.assertRaises(ValueError): audit([10,10],[])
