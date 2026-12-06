import unittest
from dispatch import load, baseline, optimize, metrics, SERVICE, SPEED
import math

class DispatchTests(unittest.TestCase):
    def setUp(self):
        self.fleet,self.calls=load()

    def test_dataset(self):
        self.assertEqual(len(self.fleet),5)
        self.assertEqual(len(self.calls),10)
        self.assertEqual(len({c.id for c in self.calls}),10)

    def test_assignments(self):
        for method in (baseline,optimize):
            missions=method(self.fleet,self.calls)
            self.assertCountEqual([m.appel for m in missions],[c.id for c in self.calls])
            self.assertTrue(all(m.ambulance in {a.id for a in self.fleet} for m in missions))

    def test_chronology_and_position(self):
        for method in (baseline,optimize):
            missions=method(self.fleet,self.calls)
            for a in self.fleet:
                last=0
                pos=(a.x,a.y)
                for m in sorted((m for m in missions if m.ambulance==a.id),key=lambda m:m.depart):
                    self.assertGreaterEqual(m.depart,last)
                    self.assertEqual((m.x0,m.y0),pos)
                    self.assertAlmostEqual(m.arrivee-m.depart,math.hypot(m.x-m.x0,m.y-m.y0)*60/SPEED)
                    self.assertAlmostEqual(m.fin-m.arrivee,SERVICE)
                    last,pos=m.fin,(m.x,m.y)

    def test_cost(self):
        self.assertLess(metrics(optimize(self.fleet,self.calls))['ponderee'],metrics(baseline(self.fleet,self.calls))['ponderee'])

    def test_reproducible(self):
        self.assertEqual(optimize(self.fleet,self.calls),optimize(self.fleet,self.calls))

if __name__=='__main__':
    unittest.main()
