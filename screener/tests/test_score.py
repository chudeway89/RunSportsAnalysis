import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import score


def g(gf, ga, home=True, uts=0):
    return dict(gf=gf, ga=ga, home=home, uts=uts)


class T(unittest.TestCase):
    def test_weights(self):
        self.assertAlmostEqual(sum(score.WEIGHTS.values()), 1.0)

    def test_poisson(self):
        p = score.poisson_probs(1.5, 1.5)
        self.assertAlmostEqual(p['HOME'], p['AWAY'], places=9)
        self.assertAlmostEqual(p['O25'] + p['U25'], 1.0, places=4)
        self.assertGreater(score.poisson_probs(2.5, 0.5)['HOME'], 0.75)

    def test_result_rates(self):
        H = [g(2, 0)] * 10          # home team always wins
        A = [g(0, 1, False)] * 10   # away team always loses
        c = score.criteria('HOME', H, A, H, A, [g(1, 0)] * 2, None, None)
        self.assertEqual(c['form'], 100); self.assertEqual(c['venue'], 100); self.assertEqual(c['h2h'], 100)
        self.assertIsNone(c['table'])
        c = score.criteria('AWAY', H, A, H, A, [], None, None)
        self.assertEqual(c['form'], 0); self.assertIsNone(c['h2h'])

    def test_goal_rates_and_shrink(self):
        H = [g(2, 1)] * 10; A = [g(1, 0, False)] * 10
        c = score.criteria('O25', H, A, H, A, [g(0, 0)], None, None)
        self.assertEqual(c['form'], 50)
        self.assertAlmostEqual(c['h2h'], (0 + 2 * 50) / 3)       # one meeting, pulled towards form

    def test_combine_skips_missing(self):
        s, c = score.combine(dict(form=60, venue=60, h2h=None, table=None, goals=60))
        self.assertAlmostEqual(s, 60); self.assertAlmostEqual(c['avail'], 60)
        s2, _ = score.combine(dict(form=60, venue=60, h2h=None, table=None, goals=60), 10)
        self.assertAlmostEqual(s2 - s, 10 * 0.05 / 0.70)

    def test_basketball(self):
        p = score.model_probs(90, 78, 'basketball')
        self.assertAlmostEqual(p['HOME'] + p['AWAY'], 1.0)
        self.assertAlmostEqual(p['HOME'], 0.8413, places=3)      # one standard deviation ahead
        H = [g(90, 80)] * 10; A = [g(70, 85, False)] * 10
        c = score.criteria('HOME', H, A, H, A, [], None, None, 'basketball')
        self.assertEqual(c['form'], 100); self.assertGreater(c['goals'], 80)

    def test_absences(self):
        self.assertEqual(score.absence_adjust('HOME', 1, 4), 6)      # the away side misses three more
        self.assertEqual(score.absence_adjust('AWAY', 1, 4), -6)
        self.assertEqual(score.absence_adjust('HOME', 9, 0), -10)    # capped
        self.assertEqual(score.absence_adjust('O25', 0, 9), 0)

    def test_caps(self):
        rows = [dict(eid=str(i), sel='O15', league=f'L{i % 6}', score=90 - i) for i in range(12)]
        rows += [dict(eid=str(100 + i), sel='HOME', league=f'M{i}', score=60 - i) for i in range(12)]
        rows.append(dict(eid='0', sel='HOME', league='L0', score=99))            # same fixture as the first row
        got = score.pick_capped(rows, 10, lambda r: r['score'], 0.4, 2)
        self.assertEqual(len(got), 8)                                            # two types, 40% each
        self.assertEqual(sum(r['sel'] == 'O15' for r in got), 4)
        self.assertEqual(sum(r['sel'] == 'HOME' for r in got), 4)
        self.assertEqual(got[0]['sel'], 'HOME')                                  # fixture 0 enters once, by its best
        self.assertEqual(len({r['eid'] for r in got}), 8)
        self.assertEqual(len(score.pick_capped(rows, 10, lambda r: r['score'], 0, 2)), 10)

    def test_learned_p(self):
        c = dict(form=80, venue=None)
        self.assertEqual(score.learned_p(70, c, 'football', 'O15', {}), 70)
        L = dict(football=dict(b=dict(form=0.2, venue=0.5), **{'class': dict(O15=-2.0)}))
        self.assertAlmostEqual(score.learned_p(70, c, 'football', 'O15', L), 70 + 0.2 * 10 - 2.0)

    def test_rest(self):
        k = 20 * 86400
        fresh, tired = [g(1, 0, uts=k - 7 * 86400)], [g(1, 0, uts=k - 2 * 86400)]
        self.assertGreater(score.rest_adjust('HOME', fresh, tired, k), 0)
        self.assertLess(score.rest_adjust('AWAY', fresh, tired, k), 0)
        self.assertEqual(score.rest_adjust('O25', fresh, tired, k), 0)


if __name__ == '__main__':
    unittest.main()
