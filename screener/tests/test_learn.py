import os, random, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import learn, run


class T(unittest.TestCase):
    def test_solve(self):
        x = learn.solve([[2.0, 1.0], [1.0, 3.0]], [5.0, 10.0])
        self.assertAlmostEqual(x[0], 1.0); self.assertAlmostEqual(x[1], 3.0)

    def rows(self, truth_weight, n=6000):
        """Results drawn from: true p = price + truth_weight x (form - price). Other criteria are noise."""
        rnd, out = random.Random(7), []
        for i in range(n):
            p = rnd.uniform(40, 85)
            r = dict(eid=str(i), p=p)
            for k in learn.score.CRITERIA:
                r[k] = str(min(99, max(1, p + rnd.gauss(0, 12))))
            true = p + truth_weight * (float(r['form']) - p)
            r['won'] = float(rnd.random() * 100 < true)
            out.append(r)
        return out

    def test_fit_finds_a_real_signal(self):
        est, n = learn.fit(self.rows(0.5))
        b, se = est['form']
        self.assertEqual(n, 6000)
        self.assertLess(abs(b - 0.5), 3 * se)
        self.assertGreater(b / se, 3)
        self.assertLess(abs(est['venue'][0] / est['venue'][1]), 3.5)

    def test_fit_finds_nothing_in_noise(self):
        est, _ = learn.fit(self.rows(0.0))
        self.assertTrue(all(abs(b / se) < 3.5 for b, se in est.values()))

    def test_side_classes(self):
        self.assertTrue(run.side_class('Italy / Serie A, Women', 'Roma v Inter'))
        self.assertTrue(run.side_class('Portugal / Liga Portugal 2', 'Sporting CP B v Coimbra'))
        self.assertTrue(run.side_class('England / Premier League 2', 'Arsenal U21 v Leeds U21'))
        self.assertFalse(run.side_class('Argentina / Liga Profesional', 'Boca Juniors v Banfield'))
        self.assertFalse(run.side_class('England / Premier League', 'Arsenal v Bournemouth'))


if __name__ == '__main__':
    unittest.main()
