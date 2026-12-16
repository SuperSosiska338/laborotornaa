import unittest
from calc.sorting import *
from calc.equation import *


class Tests(unittest.TestCase):
    def test_solve(self):
        out = solve(1,2,-3)[2]
        res = [-3,1]
        quick(out)
        quick(res)
        self.assertEqual(out, res)