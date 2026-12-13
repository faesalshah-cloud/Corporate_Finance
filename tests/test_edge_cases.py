import unittest
from types import SimpleNamespace
from models import valuation,restructuring
class EdgeTests(unittest.TestCase):
    def test_constant_perpetuity(self):
        a=SimpleNamespace(wacc=.1,terminal_growth=0,fcf=10,growth=0,debt=0,ebitda=10,exit_multiple=10)
        d=valuation(a)
        r=d[(d.wacc==.1)&(d.terminal_growth==0)].iloc[0]
        self.assertAlmostEqual(r.enterprise_value,100)
    def test_zero_interest(self):
        a=SimpleNamespace(debt=150,old_rate=0,refi_rate=0,fcf=60)
        d=restructuring(a)
        self.assertAlmostEqual(d[d.option=='existing'].principal.sum(),150)
        self.assertAlmostEqual(d[d.option=='refinance'].principal.sum(),150)
