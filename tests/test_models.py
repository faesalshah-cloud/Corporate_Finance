import unittest
import numpy as np
from run import run
class TestModels(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.r=run()
    def test_count(self): self.assertEqual(len(self.r),7)
    def test_ma(self):
        d=self.r['ma']
        np.testing.assert_allclose(d.accretion,d.eps/d.standalone_eps-1)
    def test_lbo(self):
        d=self.r['lbo']
        self.assertTrue((d.debt>=0).all())
        self.assertEqual(d.irr.notna().sum(),3)
    def test_lbo_debt_schedule_math(self):
        import pandas as pd
        from run import ROOT
        assumptions = pd.read_csv(ROOT / 'data/assumptions.csv').set_index('scenario')
        debt = self.r['lbo']
        for scenario, a in assumptions.iterrows():
            rows = debt[debt.scenario == scenario].sort_values('year')
            opening_debt = a.ebitda * a.entry_multiple * a.debt_fraction
            self.assertAlmostEqual(rows.iloc[0].interest, opening_debt * a.interest)
            self.assertTrue((rows.debt.diff().dropna() <= 1e-9).all())
            self.assertTrue((rows.repayment >= 0).all())
            self.assertTrue((rows.repayment <= rows.interest.add(rows.ebitda * .55) + 1e-9).all())
    def test_allocation(self): self.assertTrue((self.r['allocation'].cost<=120).all())
    def test_monte(self):
        self.assertEqual(len(self.r['monte_carlo']),30000)
        self.assertTrue(np.isfinite(self.r['monte_carlo'].npv).all())
    def test_valuation(self): self.assertTrue((self.r['valuation'].wacc>self.r['valuation'].terminal_growth).all())
    def test_debt(self):
        d=self.r['restructuring']
        np.testing.assert_allclose(d.groupby(['scenario','option']).closing_debt.last(),0,atol=1e-8)
    def test_distress(self): self.assertTrue(self.r['distress'].zone.isin(['safe','grey','distress']).all())
