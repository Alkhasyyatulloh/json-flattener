import unittest
from json_flattener import flatten
class T(unittest.TestCase):
    def test_nested(self):
        self.assertEqual(flatten({"a":{"b":[1,2]}}),{"a.b.0":1,"a.b.1":2})
    def test_sep(self): self.assertEqual(flatten({"a":{"b":1}},"_"),{"a_b":1})
if __name__=="__main__": unittest.main()
