import unittest
from sqlite_distinct_collation_receipt import run
fixture = {'values': ['a', 'A', None]}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'binary': 2, 'nocase': 1, 'null_count': 1})
    
    def test_builtin_nocase_does_not_fold_non_ascii(self):
        self.assertEqual(run({"values":["é","É"]})["nocase"],2)
