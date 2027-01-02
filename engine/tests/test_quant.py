# Tests for engine/quant: every formula against the worked numbers in the statistics guides, the market router, and the
# verdict logic of the decision agent. No network.
import os,sys,unittest
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from quant import core as c
from quant.domains import identify
from quant.agent import evaluate,render
class Core(unittest.TestCase):
    def test_overround_and_fair_probabilities(self):
        self.assertAlmostEqual(c.overround([.40,.35,.30]),.05)
        self.assertEqual([round(x,3) for x in c.devig([.40,.35,.30])],[.381,.333,.286])
    def test_kelly_matches_the_guide(self):
        self.assertAlmostEqual(c.kelly(.48,.6/.4),.1333,3)            # YES at 40c, p 48%
        self.assertAlmostEqual(c.kelly(.95,.1/.9),.5,3)               # 5 cent edge on a 90c contract
        self.assertAlmostEqual(c.kelly(.74,.34/.66),.235,3)           # ask 65c + 1c fee
        self.assertEqual(c.kelly(.40,.6/.4),0.0)                      # no edge, no bet
    def test_breakeven_of_the_95_cent_trader(self):
        self.assertAlmostEqual(c.breakeven(.05/.95),.95)
        self.assertAlmostEqual(c.ev(.95,.05/.95),0.0)
    def test_trades_needed(self):
        for edge,n in ((.01,11000),(.03,1200),(.05,440),(.10,110)): self.assertAlmostEqual(c.trades_needed(edge)/n,1.0,1)
        self.assertEqual(c.trades_needed(0),float('inf'))
        self.assertAlmostEqual(c.years_needed(1.5),1.78,2); self.assertAlmostEqual(c.years_needed(0.5),16.0)
    def test_bar_rises_with_ideas_tested(self):
        self.assertEqual(c.t_bar(1),2.0); self.assertAlmostEqual(c.t_bar(100),3.29,2)
    def test_shrinkage_and_bayes(self):
        self.assertAlmostEqual(c.shrink_beta(7,10),9/14)
        self.assertAlmostEqual(c.log_odds_update(.5,3.0),.75)
    def test_digital_option(self):
        self.assertAlmostEqual(c.digital_prob(1.001,1.0,.5,5),.741,2)
        self.assertAlmostEqual(c.digital_prob(1.0,1.0,.5,5),.5,2)
    def test_poisson_grid_and_dixon_coles(self):
        m=c.grid_markets(c.poisson_grid(1.6,1.1)); d=c.grid_markets(c.poisson_grid(1.6,1.1,-0.1))
        self.assertAlmostEqual(m['home'],.490,2); self.assertAlmostEqual(m['draw'],.249,2); self.assertAlmostEqual(m['over'],.506,2)
        self.assertAlmostEqual(d['draw'],.273,2); self.assertGreater(d['draw'],m['draw'])
        self.assertAlmostEqual(sum(c.poisson_grid(1.6,1.1,-0.1).values()),1.0)
    def test_elo_and_glicko(self):
        self.assertAlmostEqual(c.elo_expect(1600,1500),.64,2); self.assertAlmostEqual(c.elo_update(1600,1500,1),1607.2,1)
        self.assertAlmostEqual(c.glicko_expect(1600,1500,350),.60,2)
    def test_scores(self):
        self.assertAlmostEqual(c.brier([.8,.99],[1,0]),(.04+.9801)/2); self.assertAlmostEqual(c.logloss([.8],[1]),.223,3)
        self.assertGreater(c.skill([.9,.1],[.6,.4],[1,0]),0); self.assertAlmostEqual(c.psi([.1,.2,.4,.2,.1],[.05,.15,.35,.25,.2]),.136,3)
    def test_clustered_t_counts_one_event_once(self):
        xs=[.1]*10+[-.1]*10
        free=c.tstat(xs+[.3]*10); grouped=c.tstat(xs+[.3]*10,['a']*10+['b']*10+['c']*10)
        self.assertGreater(abs(free['t']),abs(grouped['t'])); self.assertEqual(grouped['groups'],3)
    def test_cusum_alarms_on_a_drop_and_stays_quiet_without_one(self):
        self.assertIsNone(c.cusum([0.0]*300,0,1,.25,8,'down')['alarm'])
        self.assertIsNotNone(c.cusum([0.0]*50+[-1.0]*50,0,1,.25,8,'down')['alarm'])
        self.assertIsNone(c.cusum([0.0]*50+[-1.0]*50,0,1,.25,8,'up')['alarm'])
    def test_evidence_levels(self):
        self.assertEqual(c.evidence_level(10,1,1,9,3),0); self.assertEqual(c.evidence_level(100,-.1,.0,0,3),1)
        self.assertEqual(c.evidence_level(100,.1,.02,1.5,3),2); self.assertEqual(c.evidence_level(100,.1,.02,3.5,3),3)
        self.assertEqual(c.evidence_level(100,.1,.02,3.5,3,.01,.005),4)
    def test_replay_is_repeatable_and_matches_the_guide(self):
        r=[1.0]*55+[-1.0]*45; a=c.simulate(r,.02,500,1500); b=c.simulate(r,.02,500,1500)
        self.assertEqual(a,b); self.assertAlmostEqual(a['median'],2.46,0); self.assertLess(a['below_start'],.06)
        self.assertLess(c.simulate(r,.20,500,300)['median'],1.0)      # twice Kelly loses
    def test_position_size_and_base_rate(self):
        self.assertAlmostEqual(c.position_size(10000,.01,.0040),25000); self.assertAlmostEqual(c.random_walk_base(1,2),1/3)
class Router(unittest.TestCase):
    def test_each_market_is_recognised(self):
        for text,d in (('SportyBet booking code NW2DLZ accumulator','sports_betting'),('Polymarket contract resolves Friday, YES at 40 cents','prediction_market'),
                       ('buy 100 shares of $AAPL before earnings','equities'),('long EUR/USD, 40 pip stop','forex'),('altcoin long, funding rate negative','crypto')):
            self.assertEqual(identify(text)['domain'],d,text)
    def test_fields_decide_and_domain_overrides(self):
        self.assertEqual(identify({'odds':1.4})['domain'],'sports_betting'); self.assertEqual(identify({'ask':.4,'bid':.38})['domain'],'prediction_market')
        self.assertEqual(identify({'odds':1.4,'domain':'forex'})['domain'],'forex')
    def test_btc_contract_is_a_prediction_market_not_a_coin_trade(self):
        self.assertEqual(identify('Polymarket 15 minute BTC up/down market')['domain'],'prediction_market')
    def test_unknown_market_is_not_guessed(self):
        self.assertIsNone(identify('what should I do today')['domain']); self.assertEqual(evaluate('what should I do today')['verdict'],'NO TRADE YET')
class Agent(unittest.TestCase):
    REC=lambda self,win,n=400,price=.5: [dict(y=1 if i%100<win else 0,price=price,day=f'd{i%80}',close=price+.01) for i in range(n)]
    def test_no_reason_means_no_trade_yet(self):
        self.assertEqual(evaluate({'odds':1.39,'house_p':.696,'p':.9})['verdict'],'NO TRADE YET')
        self.assertEqual(evaluate({'odds':1.39,'house_p':.696})['verdict'],'NO TRADE YET')
    def test_edge_inside_error_is_skipped(self):
        o=evaluate({'odds':1.39,'house_p':.696,'p':.72,'why':'x'}); self.assertEqual(o['verdict'],'SKIP'); self.assertEqual(o['stake'],0)
    def test_sports_divergence_rule(self):
        self.assertEqual(evaluate({'odds':2.0,'house_p':.47,'p':.70,'why':'x'})['verdict'],'SKIP')
    def test_unproven_edge_is_paper_traded_with_no_stake(self):
        o=evaluate({'ask':.65,'bid':.63,'fee':.01,'p':.74,'why':'model'}); self.assertEqual(o['verdict'],'PAPER TRADE'); self.assertEqual(o['stake'],0)
        self.assertAlmostEqual(o['kelly_full'],.235,3); self.assertTrue(o['assumptions'])
    def test_record_moves_the_verdict_and_caps_hold(self):
        base={'ask':.50,'bid':.48,'p':.60,'why':'model'}
        lead=evaluate(dict(base,record=self.REC(53))); self.assertEqual(lead['verdict'],'SMALL'); self.assertLessEqual(lead['stake'],.005)
        good=evaluate(dict(base,record=self.REC(62))); self.assertEqual(good['verdict'],'TRADE'); self.assertLessEqual(good['stake'],.05); self.assertGreater(good['stake'],.005)
        self.assertEqual(evaluate(dict(base,record=self.REC(62),theme_open=.15))['stake'],0)
        self.assertEqual(evaluate(dict(base,record=self.REC(45)))['verdict'],'PAPER TRADE')
    def test_trade_uses_random_walk_base_and_costs(self):
        o=evaluate({'pair':'EUR/USD','entry':1.0850,'stop':1.0810,'target':1.0930,'spread':.0001,'p':.45,'why':'x'})
        self.assertEqual(o['domain'],'forex'); self.assertAlmostEqual(o['base'],1/3,3); self.assertGreater(o['breakeven'],o['base'])
        self.assertEqual(evaluate({'ticker':'X','entry':10,'stop':9,'target':12,'p':.30,'why':'x'})['verdict'],'SKIP')
    def test_accumulator_is_one_bet(self):
        o=evaluate({'legs':[dict(odds=1.39,house_p=.696,p=.70),dict(odds=1.34,house_p=.724,p=.73)],'why':'x'})
        self.assertAlmostEqual(o['base'],.696*.724,4); self.assertLess(o['expected_return_at_market'],1.0)
    def test_buying_no(self):
        o=evaluate({'ask':.40,'bid':.38,'side':'no','p':.70,'why':'x'}); self.assertAlmostEqual(o['breakeven'],.62,3)
    def test_report_renders(self):
        self.assertIn('Verdict:',render(evaluate({'odds':1.5,'house_p':.64,'p':.66,'why':'x'}))); self.assertIn('Verdict:',render(evaluate('long EUR/USD')))
if __name__=='__main__': unittest.main()
