# Unit tests for the parts where a silent error costs most: settlement rules, the leg gates, the step-health wrapper
# and the result parser that crashed for 16 days in November.  Run from engine/:  python3 -m unittest discover -s tests
import os,sys,json,unittest,tempfile,subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); ENG=os.path.dirname(HERE)
sys.path.insert(0,ENG); os.chdir(ENG)
import tape_grade,tapelib,build_tickets,sr

def fb(fh,fa,h1=None):
    d=dict(fh=fh,fa=fa,rh=fh,ra=fa,winner=None,sid=1,soccer=True,per=[],stats=None)
    if h1: d.update(h1h=h1[0],h1a=h1[1])
    return d
def o(mid,desc,spec=None,odds=2.0,mdesc=''):
    return dict(eid='sr:match:1',sport='football',mid=mid,spec=spec,desc=desc,mdesc=mdesc,odds=odds,oid='1')

class Settlement(unittest.TestCase):
    def test_1x2(self):
        self.assertIs(tape_grade.settle(o('1','Home'),fb(2,1)),True)
        self.assertIs(tape_grade.settle(o('1','Draw'),fb(2,1)),False)
        self.assertIs(tape_grade.settle(o('1','Away'),fb(0,3)),True)
    def test_over_under_half_line(self):
        self.assertIs(tape_grade.settle(o('18','Over 2.5','total=2.5'),fb(2,1)),True)
        self.assertIs(tape_grade.settle(o('18','Under 2.5','total=2.5'),fb(2,1)),False)
    def test_integer_line_exact_is_void(self):          # L71/L80: Over 3 on exactly 3 goals is refunded
        self.assertEqual(tape_grade.settle(o('18','Over 3','total=3'),fb(2,1)),'V')
        self.assertIs(tape_grade.settle(o('18','Over 3','total=3'),fb(3,1)),True)
        self.assertIs(tape_grade.settle(o('18','Over 3','total=3'),fb(1,1)),False)
    def test_dnb_draw_is_void(self):
        self.assertEqual(tape_grade.settle(o('11','Home'),fb(1,1)),'V')
        self.assertIs(tape_grade.settle(o('11','Home'),fb(2,1)),True)
    def test_asian_handicap_whole_line(self):           # L24: exact margin on a whole-number line is refunded
        self.assertEqual(tape_grade.settle(o('16','Home (-1.0)','hcp=-1'),fb(2,1)),'V')
        self.assertIs(tape_grade.settle(o('16','Home (-1.0)','hcp=-1'),fb(3,1)),True)
        self.assertIs(tape_grade.settle(o('16','Away (+1.5)','hcp=-1.5'),fb(2,1)),True)

class ResultParser(unittest.TestCase):
    def test_period_keys_like_ft_do_not_crash(self):    # the Nov 4-20 crash: sorted() ran int('t') on the 'ft' key
        fake=dict(_id=1,_sid=4,status={'name':'Ended'},result={'home':3,'away':2,'winner':'home'},
                  periods={'ft':{'home':3,'away':2},'p1':{'home':1,'away':0},'p2':{'home':1,'away':1},'p3':{'home':1,'away':1},'ot':{'home':0,'away':0}})
        orig=sr.match_info; sr.match_info=lambda mid,maxage=None:fake
        try: r=tape_grade.result('sr:match:1',start=1)
        finally: sr.match_info=orig
        self.assertEqual(r['per'],[(1,0),(1,1),(1,1)]); self.assertEqual((r['fh'],r['fa']),(3,2))
    def test_unfinished_match_is_refetched_not_cached_forever(self):
        calls=[]
        def fake(mid,maxage=None):
            calls.append(maxage); return dict(_id=1,_sid=1,status={'name':'Not started'},result={})
        orig=sr.match_info; sr.match_info=fake
        try: r=tape_grade.result('sr:match:1',start=1)        # kick-off long ago
        finally: sr.match_info=orig
        self.assertIsNone(r); self.assertEqual(calls,[None,2*3600])

class Gates(unittest.TestCase):
    def leg(self,**k): return dict(dict(mid='18',spec='total=2.5',desc='Over 2.5',odds=1.4,p=0.7,sport='football'),**k)
    def test_ok(self): self.assertIsNone(build_tickets.gate(self.leg(),0.5,'England / Premier League'))
    def test_short_ticket_shape_and_match_winner_cap(self):
        mk=lambda i,mid,odds,cost: dict(eid=f'e{i}',mid=mid,sport='football',ctry=f'c{i}',lg=f'l{i}',kind='S',odds=odds,p=.6,cost=cost,spec='',desc='Home')
        win=[mk(i,'1',1.45,.1+i/1000) for i in range(6)]; dnb=[mk(i,'11',1.45,.5+i/1000) for i in range(10,20)]; long=[mk(i,'11',1.9,.01) for i in range(30,40)]
        T=build_tickets.build(win+dnb+long,2.9,set())
        self.assertEqual(sum(l['mid']=='1' for l in T),1); self.assertTrue(all(1.30<=l['odds']<=1.50 for l in T)); self.assertEqual(len(T),3)
        T=build_tickets.build([mk(i,'1',1.9,.1) for i in range(12)]+[mk(i,'11',1.9,.5) for i in range(20,32)],50,set())
        self.assertEqual(sum(l['mid']=='1' for l in T),2); self.assertGreater(len(T),4)
    def test_cost_rules(self):
        g=build_tickets.gate
        self.assertIsNone(g(self.leg(desc='Under 3.5',spec='total=3.5',p=0.70,odds=1.35),0.5,'x'))          # no value gate on Unders
        self.assertIsNone(g(self.leg(desc='Over 3',spec='total=3',p=0.68,odds=1.42),0.5,'x'))              # push lines are the cheapest
        self.assertIn('double chance',g(self.leg(mid='10',spec='',desc='Home or Draw',p=0.70,odds=1.35),0.5,'x'))
        self.assertIn('margin',g(self.leg(mid='1',spec='',desc='Home',p=0.55,odds=1.60),0.5,'x'))          # 12% margin: dear
        self.assertIsNone(g(self.leg(mid='1',spec='',desc='Home',p=0.36,odds=2.60),0.5,'x'))               # up to 3.00 allowed
        self.assertIn('odds',g(self.leg(odds=1.25,p=0.77),0.5,'x')); self.assertIn('odds',g(self.leg(odds=3.2,p=0.30),0.5,'x'))
    def test_cheaper_instrument_for_the_same_bet(self):
        mk=lambda i,spec,outs,st=0: dict(id=i,specifier=spec,status=st,desc='m',outcomes=[dict(id=str(n),desc=d,odds=str(o),probability=str(p),isActive=a) for n,(d,o,p,a) in enumerate(outs)])
        M=[mk(10,None,[('Home or Draw',1.46,0.63,1),('Draw or Away',1.41,0.66,1)]),mk(16,'hcp=0.5',[('Home (+0.5)',1.50,0.63,1),('Away (-0.5)',2.40,0.37,1)]),
           mk(16,'hcp=-0.5',[('Home (-0.5)',2.55,0.36,1),('Away (+0.5)',1.45,0.66,0)]),mk(1,None,[('Home',2.60,0.36,1),('Away',2.35,0.37,1)]),mk(11,None,[('Home',1.80,0.5,1)],st=2)]
        c=build_tickets.cheaper
        self.assertEqual(c('10','','Home or Draw',M)[:4],('16','hcp=0.5','Home (+0.5)',1.50))         # Asian +0.5 pays more
        self.assertEqual(c('16','hcp=-0.5','Home (-0.5)',M)[:4],('1','','Home',2.60))                  # 1X2 pays more than Asian -0.5
        self.assertEqual(c('1','','Away',M)[:4],('16','hcp=0.5','Away (-0.5)',2.40))
        self.assertEqual(c('10','','Draw or Away',M)[:4],('10','','Draw or Away',1.41))                # its Asian twin is inactive
        self.assertIsNone(c('11','','Home',M)); self.assertIsNone(c('18','total=2.5','Over 2.5',M))    # suspended / not offered
    def test_odds_band(self): self.assertIn('odds',build_tickets.gate(self.leg(odds=1.10),0.5,'x'))
    def test_catch_vs_strong_favourite(self):
        self.assertIn('+2.5',build_tickets.gate(self.leg(mid='16',spec='hcp=2.5',desc='Home (+2.5)',odds=1.3,p=0.73),0.65,'x'))
        self.assertIsNone(build_tickets.gate(self.leg(mid='16',spec='hcp=2',desc='Home (+2.0)',odds=1.3,p=0.73),0.65,'x'))
    def test_away_gate(self): self.assertIn('away',build_tickets.gate(self.leg(mid='1',spec='',desc='Away',odds=1.5,p=0.62),0.62,'x'))
    def test_basketball(self):
        self.assertIn('ML',build_tickets.gate(self.leg(mid='219',spec='',desc='Home',odds=1.3,p=0.72,sport='basketball'),0,'x'))
        self.assertIn('NCAA',build_tickets.gate(self.leg(mid='223',spec='hcp=5.5',desc='Home (+5.5)',odds=1.3,p=0.78,sport='basketball'),0,'USA / NCAA, Regular Season'))
    def test_build_respects_caps_and_target(self):
        c=[dict(eid=str(i),odds=1.3,p=0.76,cost=1.0+i/100,ctry='A' if i<8 else 'B',sport='football',kind='R') for i in range(16)]
        T=build_tickets.build(c,5,set(),ctry_cap=3)
        self.assertLessEqual(sum(l['ctry']=='A' for l in T),3); self.assertEqual(len({l['eid'] for l in T}),len(T))

class Health(unittest.TestCase):
    def test_failure_is_recorded_and_check_fails(self):
        import health
        with tempfile.TemporaryDirectory() as d:
            old=health.F; health.F=os.path.join(d,'health.json')
            try:
                health.main(['reset'])
                self.assertEqual(health.main(['run','good','--',sys.executable,'-c','pass']),0)
                self.assertEqual(health.main(['run','bad','--',sys.executable,'-c','raise SystemExit(3)']),0)   # pipeline goes on
                h=json.load(open(health.F)); self.assertTrue(h['steps']['good']['ok']); self.assertFalse(h['steps']['bad']['ok'])
                self.assertEqual(health.main(['check']),1)
            finally: health.F=old

class Tape(unittest.TestCase):
    def test_file_date_and_order(self):
        self.assertEqual(tapelib.file_date('x/2026-11-20_214234_session.csv.gz'),'2026-11-20')
        self.assertLess('2026-10-12.csv.gz','2026-10-12_000837_ci.csv.gz')
    def test_every_script_compiles(self):
        r=subprocess.run([sys.executable,'-m','compileall','-q','.'],capture_output=True,text=True,cwd=ENG)
        self.assertEqual(r.returncode,0,r.stdout[-400:])

class Learning(unittest.TestCase):
    def test_slice_keys(self):
        import learn_keys as k
        self.assertEqual(k.side(dict(desc='Over 2.5')),'Over'); self.assertEqual(k.side(dict(desc='Home (+1.5)')),'Home receiving')
        self.assertEqual(k.side(dict(desc='Away (-1.0)')),'Away giving'); self.assertEqual(k.band(1.25),'<1.30'); self.assertEqual(k.band(2.2),'2.20-3.99')
    def test_adjust_applies_learned_correction_and_clamps(self):
        l=dict(sport='football',mid='18',mdesc='Over/Under',odds=1.25,p=0.80)
        L={'calibration':{'football|18|Over/Under|Over|<1.30':0.02}}
        q,adj=build_tickets.adjust(l,L,'Over'); self.assertAlmostEqual(q,0.82); self.assertEqual(adj,0.02)
        q,adj=build_tickets.adjust(l,{},'Over'); self.assertEqual((q,adj),(0.80,0.0))

class Builder(unittest.TestCase):
    def test_at_most_half_the_legs_are_under_1_30(self):     # P6: short prices are padding with a rare large loss
        mk=lambda i,o:dict(eid=f'e{i}',ctry=f'c{i}',sport='football',kind='R',lg=f'l{i}',odds=o,cost=i,mid='11',desc='Home',spec='')
        cands=[mk(i,1.2) for i in range(12)]+[mk(20+i,1.5) for i in range(12)]
        T=build_tickets.build(cands,50,set())
        self.assertLessEqual(sum(l['odds']<1.3 for l in T),len(T)/2+1e-9); self.assertGreater(len(T),6)

class Scorecard(unittest.TestCase):
    def _rows(self):
        rows=[]
        for d in range(20):
            for i in range(10):
                rows.append(dict(key=f'k{d}_{i}',posted=f'2026-11-{d+1:02d}',odds=1.25,hp=0.76,y=1.0 if i<8 else 0.0,res='W' if i<8 else 'L'))
        return rows
    def test_legs_are_priced_from_the_tape_not_the_ledger(self):
        # The ledger price of a lost leg seen after the game is collapsed (13.0 / 0.02). The old filter dropped it and
        # kept the winners, which showed an edge that was not there. Both legs must be kept, at the pre-kick-off price.
        import gzip,tempfile,audit_edge,scorecard as sc
        d=tempfile.mkdtemp(); os.makedirs(os.path.join(d,'tape')); ko=1_800_000_000_000
        with gzip.open(os.path.join(d,'tape','2027-01-14_220000_ci.csv.gz'),'wt') as g:
            g.write(f'sr:match:1,football,L,a v b,{ko},18,O/U,total=2.5,Over 2.5,12,1.50,0.63\n')
            g.write(f'sr:match:2,football,L,c v d,{ko},18,O/U,total=2.5,Over 2.5,12,1.50,0.63\n')
            g.write(f'sr:match:3,football,L,e v f,{ko-10**10},18,O/U,total=2.5,Over 2.5,12,1.50,0.63\n')     # stored after kick-off: unusable
        legs=[dict(key='sr:match:1|18|total=2.5|12',ko=ko,posted='2027-01-15',odds=1.07,hp=0.90,res='W'),
              dict(key='sr:match:2|18|total=2.5|12',ko=ko,posted='2027-01-15',odds=13.0,hp=0.02,res='L'),
              dict(key='sr:match:3|18|total=2.5|12',ko=ko-10**10,posted='2027-01-15',odds=1.5,hp=0.63,res='W'),
              dict(key='sr:match:4|18|total=2.5|12',ko=ko,posted='2027-01-15',odds=1.5,hp=0.63,res='W')]
        open(os.path.join(d,'legs.jsonl'),'w').write(''.join(json.dumps(l)+'\n' for l in legs))
        open(os.path.join(d,'forecasts.jsonl'),'w').write(json.dumps(dict(key='sr:match:4|18|total=2.5|12',p=.7,hp=.65,odds=1.45))+'\n')
        old=(sc.PT,audit_edge.PT); sc.PT=audit_edge.PT=d
        try: rows,out=sc.load()
        finally: sc.PT,audit_edge.PT=old
        got={r['key'][9]:(r['odds'],r['hp'],r['_src'],r['y']) for r in rows}
        self.assertEqual(got,{'1':(1.5,0.63,'tape',1.0),'2':(1.5,0.63,'tape',0.0),'4':(1.45,0.65,'forecast log',1.0)}); self.assertEqual(out,1)
        self.assertFalse(sc.clean(dict(res='V',odds=1.25,hp=0.76)))
    def test_edge_need_and_shrinkage(self):
        import scorecard as sc
        b=sc.score(self._rows())['bands']['<1.30']
        self.assertAlmostEqual(b['edge'],0.04); self.assertAlmostEqual(b['need'],1/1.25-0.76); self.assertAlmostEqual(b['roi'],0.0)
        self.assertLess(b['shrunk'],b['edge']); self.assertGreater(b['shrunk'],0)
        self.assertEqual(sc.verdict(0.04,0.004,0.03,0.04,0.04),'PROVEN'); self.assertEqual(sc.verdict(0.04,0.02,0.03,0.05,0.03),'LEAD')
        self.assertEqual(sc.verdict(0.04,0.004,0.03,0.04,0.04,bar=3),'LEAD')        # 2.5 standard errors clears 2 but not 3
        self.assertEqual(sc.verdict(-0.02,0.01,0.03,0,0),'LOSING'); self.assertEqual(sc.verdict(0.02,0.02,0.03,0,0),'NOT SHOWN')
    def test_proof_and_sizing(self):
        import scorecard as sc
        self.assertAlmostEqual(sc.t_bar(1),1.645,2); self.assertAlmostEqual(sc.t_bar(100),3.29,2)
        self.assertAlmostEqual(sc.legs_needed(0.05,0.45),440,-1); self.assertEqual(sc.legs_needed(0,0.45),float('inf'))   # the guide's table
        self.assertAlmostEqual(sc.kelly(0.55,2.0),0.10); self.assertEqual(sc.kelly(0.50,2.0),0.0)
        self.assertAlmostEqual(sc.kelly(0.48,1/0.40),(0.48-0.40)/(1-0.40))                                               # = (p-c)/(1-c)
        b=sc.score(self._rows())['bands']['<1.30']
        self.assertEqual(b['stake'],0.0); self.assertEqual(b['level'],1)            # 80% winners at 1.25 only breaks even: no stake
    def test_simulation_is_repeatable_and_respects_the_day_cap(self):
        import scorecard as sc
        rows=self._rows(); a=sc.simulate(rows,lambda l:0.05); b=sc.simulate(rows,lambda l:0.05)
        self.assertEqual(a,b); self.assertAlmostEqual(a['median'],1.0,2)             # zero-edge record ends where it started
        self.assertIsNone(sc.simulate(rows[:30],lambda l:0.01))                      # under 10 days: no simulation
    def test_brier_skill_of_our_forecasts(self):
        import scorecard as sc
        rows=self._rows(); F={l['key']:dict(p=0.80) for l in rows}
        u=sc.score(rows,F)['ours']; self.assertGreater(u['skill'],0); self.assertAlmostEqual(u['brier_ours'],0.16)
    def test_forecast_log_writes_once_and_never_after_kickoff(self):
        import forecast_log as fl,time
        with tempfile.TemporaryDirectory() as d:
            p=os.path.join(d,'f.jsonl'); now=time.time()*1000
            legs=[dict(eid='sr:match:1',mid='18',spec='total=1.5',oid='12',mp=0.8,ko=now+3.6e6),dict(eid='sr:match:2',mid='1',spec='',oid='1',mp=0.7,ko=now-1)]
            self.assertEqual(fl.log(legs,'AAAAAA','2026-12-16',p),1); self.assertEqual(fl.log(legs,'BBBBBB','2026-12-16',p),0)
            self.assertEqual(len(open(p).readlines()),1)

if __name__=='__main__': unittest.main()
