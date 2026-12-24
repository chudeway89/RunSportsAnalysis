# Tests for the Dec 2026 daily-run repair: the paced SportyBet client, the single harvest, the step wrapper and the
# tape freshness check.  No network: every transport is a fake.
import json,os,sys,tempfile,time,unittest
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
import sporty,harvest,health,tape_fresh
LIMIT=json.dumps({'bizCode':19411,'innerMsg':'Rate Limit Exceeded'})
OK=lambda data: json.dumps({'bizCode':10000,'data':data})
class Clock:
    def __init__(self): self.t=0.0
    def __call__(self): return self.t
    def sleep(self,s): self.t+=s
def client(replies):
    """-> (call kwargs, clock, list of requests made). replies: list of (status, text), last one repeats."""
    ck=Clock(); seen=[]
    def transport(method,url,body,timeout):
        seen.append((method,url,body)); return replies[min(len(seen)-1,len(replies)-1)]
    return dict(transport=transport,sleep=ck.sleep,clock=ck,pacer=sporty.Pacer(gap=4,clock=ck,sleep=ck.sleep)),ck,seen
class Sporty(unittest.TestCase):
    def test_rate_limit_reply_is_waited_out_not_read_as_data(self):
        kw,ck,seen=client([(200,LIMIT),(200,LIMIT),(200,OK([1]))])
        self.assertEqual(sporty.call('GET','x',**kw)['data'],[1])
        self.assertEqual(len(seen),3); self.assertGreaterEqual(ck.t,60)       # 20s then 40s at least
        self.assertEqual(kw['pacer'].limited,2); self.assertGreater(kw['pacer'].gap,4)
    def test_still_limited_raises_RateLimited(self):
        kw,ck,seen=client([(200,LIMIT)])
        with self.assertRaises(sporty.RateLimited): sporty.call('GET','x',tries=3,**kw)
    def test_deadline_bounds_the_waiting(self):
        kw,ck,seen=client([(200,LIMIT)])
        with self.assertRaises(sporty.RateLimited): sporty.call('GET','x',deadline=30,**kw)
        self.assertLess(ck.t,30)
        ck.t=100
        with self.assertRaises(sporty.DeadlineExceeded): sporty.call('GET','x',deadline=30,**kw)
    def test_bulk_5xx_and_timeout_mean_too_big(self):
        for reply in ((504,'<html>gateway</html>'),(0,'timeout')):
            kw,ck,seen=client([reply])
            with self.assertRaises(sporty.TooBig): sporty.call('POST','x',body=[],bulk=True,**kw)
            self.assertEqual(len(seen),1)
    def test_garbage_is_retried_then_fails_never_empty(self):
        kw,ck,seen=client([(200,'<html>')])
        with self.assertRaises(sporty.FetchFailed): sporty.call('GET','x',tries=3,**kw)
        self.assertEqual(len(seen),3)
    def test_definite_refusal_is_not_repeated(self):
        kw,ck,seen=client([(200,json.dumps({'bizCode':19000,'message':'The code is invalid.'}))])
        with self.assertRaises(sporty.FetchFailed) as cm: sporty.call('GET','x',**kw)
        self.assertEqual(len(seen),1); self.assertIn('bizCode 19000',str(cm.exception))
    def test_pacer_keeps_the_gap(self):
        kw,ck,seen=client([(200,OK([]))])
        for _ in range(5): sporty.call('GET','x',**kw)
        self.assertGreaterEqual(ck.t,16)
NOW=1_800_000_000_000; H=3600*1000
def ev(eid,start,home='A',mk=None,cat='England'):
    return {'eventId':eid,'estimateStartTime':start,'homeTeamName':home,'awayTeamName':'B','totalMarketSize':9,
            'sport':{'category':{'name':cat}},
            'markets':mk if mk is not None else [{'id':'1','desc':'1X2','status':0,'outcomes':[
                {'id':'1','odds':'1.50','probability':'0.62','isActive':1,'desc':'Home'},
                {'id':'3','odds':'5.0','probability':'0.2','isActive':0,'desc':'Away'}]},
                {'id':'18','desc':'O/U','status':2,'specifier':'total=2.5','outcomes':[{'id':'12','odds':'1.9','probability':'0.5','isActive':1,'desc':'Over'}]}]}
SPORTLIST={'bizCode':10000,'data':[
    {'id':'sr:sport:1','name':'Football','eventSize':3,'categories':[{'name':'England','tournaments':[
        {'id':'t1','name':'PL','eventSize':2},{'id':'t2','name':'Ch','eventSize':1}]}]},
    {'id':'sr:sport:5','name':'Tennis','eventSize':9,'categories':[{'name':'ATP','tournaments':[{'id':'t9','name':'X','eventSize':9}]}]},
    {'id':'sr:sport:2','name':'Basketball','eventSize':6,'categories':[{'name':'USA','tournaments':[{'id':'b1','name':'NBA','eventSize':6}]}]}]}
class Harvest(unittest.TestCase):
    def test_directory_keeps_team_sports_only(self):
        d=harvest.directory(SPORTLIST)
        self.assertEqual([x['name'] for x in d],['Football','Basketball'])
        self.assertEqual(d[0]['tournaments'][0],('t1',2,'England / PL'))
    def test_plan_respects_both_limits(self):
        t=[(f't{i}',10,'') for i in range(20)]
        g=harvest.plan(t,tour_chunk=8,event_chunk=45)
        self.assertEqual(sum(len(x) for x in g),20); self.assertTrue(all(len(x)<=4 for x in g))
        self.assertEqual(harvest.plan([('a',500,''),('b',1,'')]),[['a'],['b']])
        self.assertTrue(all(len(x)<=8 for x in harvest.plan([(f't{i}',0,'') for i in range(30)])))
    def test_merge_window_virtual_and_dedup(self):
        E={}
        reply={'data':[{'name':'PL','categoryName':'England','events':[ev('e1',NOW+H),ev('late',NOW+99*H),ev('past',NOW-H),
               ev('srl',NOW+H,home='Arsenal SRL'),ev('sim',NOW+H,cat='Simulated Reality League')]}]}
        harvest.merge(E,reply,'football','sr:sport:1',NOW,NOW+30*H); harvest.merge(E,reply,'football','sr:sport:1',NOW,NOW+30*H)
        self.assertEqual(list(E),['e1'])
        self.assertEqual(len(E['e1']['mk']),1)             # inactive outcome and suspended market dropped, no duplicates
        self.assertEqual(E['e1']['mk'][0],{'mid':'1','spec':None,'mdesc':'1X2','desc':'Home','odds':1.5,'p':0.62,'oid':'1'})
        self.assertEqual(E['e1']['lg'],'England / PL')
    def test_fetch_splits_tournaments_then_markets(self):
        asked=[]
        def call(method,url,body=None,**kw):
            b=body[0]; t=b['tournamentId'][0]; m=b['marketId'].split(','); asked.append((len(t),len(m)))
            if len(t)>1 or len(m)>6: raise sporty.TooBig('504')
            return {'data':[]}
        r=harvest.fetch('s',['a','b'],[str(i) for i in range(12)],None,call)
        self.assertEqual(len(r),4); self.assertEqual(asked[0],(2,12)); self.assertEqual(asked[-1],(1,6))
        def never(method,url,body=None,**kw): raise sporty.TooBig('504')
        with self.assertRaises(sporty.TooBig): harvest.fetch('s',['a'],['1','2'],None,never)
    def fake(self,limit_on=None):
        def call(method,url,body=None,**kw):
            if 'sportList' in url: return SPORTLIST
            sid=body[0]['sportId']
            if sid==limit_on: raise sporty.RateLimited('rate limited')
            n={'sr:sport:1':3,'sr:sport:2':6}[sid]
            return {'data':[{'name':'L','categoryName':'C','events':[ev(f'{sid}-{i}',NOW+H*(i+1)) for i in range(n)]}]}
        return call
    def test_harvest_end_to_end_and_board_view(self):
        E,S=harvest.harvest(30,call=self.fake(),now_ms=NOW,markets={},log=lambda *a,**k:None,clock=Clock())
        self.assertEqual(S['events'],9); self.assertEqual(S['sports']['football']['got'],3)
        self.assertEqual(harvest.verdict(S,min_events=5),'')
        self.assertEqual({e['sport'] for e in E},{'football','basketball'})
        self.assertTrue(all(set(('sport','sid','eid','home','away','lg','start','ko','fx','mk'))<=set(e) for e in E))
        json.dumps(E)                                       # must be serialisable (no sets left inside)
        E[0]['lg']='England / PL Women'; E[1]['start']=NOW+60*1000
        self.assertEqual(len(harvest.board_view(E,NOW)),7)
    def test_rate_limited_harvest_is_a_failure_not_an_empty_day(self):
        E,S=harvest.harvest(30,call=self.fake(limit_on='sr:sport:1'),now_ms=NOW,markets={},log=lambda *a,**k:None,clock=Clock())
        self.assertIn('rate limited',harvest.verdict(S))
        E,S=harvest.harvest(30,call=self.fake(limit_on='sr:sport:2'),now_ms=NOW,markets={},log=lambda *a,**k:None,clock=Clock())
        self.assertTrue(harvest.verdict(S,min_events=1)); self.assertEqual(len(E),3)   # partial data kept, still failed
    def test_verdict_rules(self):
        base=dict(aborted='',failed=[],events=100,listed=150,no_markets=0,sports={'football':dict(listed=100,got=80,requests=10,failed=0),'rugby':dict(listed=2,got=0,requests=1,failed=0)})
        self.assertEqual(harvest.verdict(base),'')
        self.assertTrue(harvest.verdict(dict(base,events=3)))
        self.assertTrue(harvest.verdict(dict(base,events=20)))                # 20 of 150 listed
        self.assertTrue(harvest.verdict(dict(base,no_markets=40)))
        self.assertTrue(harvest.verdict(dict(base,failed=['x','y','z'])))
        self.assertTrue(harvest.verdict(dict(base,sports={})))
        s=dict(base,sports=dict(base['sports'],basketball=dict(listed=30,got=0,requests=2,failed=0)))
        self.assertIn('basketball',harvest.verdict(s))
    def test_main_writes_nothing_and_fails_when_the_api_refuses(self):
        d=tempfile.mkdtemp(); out=os.path.join(d,'t.json'); board=os.path.join(d,'b.json'); open(out,'w').write('[1]')
        real=harvest.harvest
        def refuse(*a,**k): raise sporty.RateLimited('rate limited (bizCode 19411) after 5 tries')
        harvest.harvest=refuse
        try: rc=harvest.main(['30','--out',out,'--board',board,'--summary',os.path.join(d,'s.json'),'--no-discover'])
        finally: harvest.harvest=real
        self.assertEqual(rc,1); self.assertFalse(os.path.exists(out)); self.assertFalse(os.path.exists(board))   # stale file removed too
        self.assertFalse(json.load(open(os.path.join(d,'s.json')))['ok'])
class Health(unittest.TestCase):
    def setUp(self): self.old=health.F; health.F=os.path.join(tempfile.mkdtemp(),'h.json'); health.main(['reset'])
    def tearDown(self): health.F=self.old
    def test_orphan_cannot_hold_the_step_open(self):
        t=time.time()
        code='import subprocess,sys;subprocess.Popen(["sleep","40"]);sys.stderr.write("rate limited\\n");sys.exit(3)'
        rc,lines,sec=health.run_step([sys.executable,'-c',code],timeout=30)
        self.assertEqual(rc,3); self.assertLess(time.time()-t,10); self.assertIn('rate limited',lines)
    def test_timeout_kills_the_whole_group_and_keeps_stderr(self):
        d=tempfile.mkdtemp(); mark=os.path.join(d,'alive')
        rc,lines,sec=health.run_step(['sh','-c',f'echo slow api >&2; (sleep 6; touch {mark}) & sleep 60'],timeout=1)
        self.assertEqual(rc,124); self.assertIn('slow api',lines); self.assertIn('timeout after 1s',lines[-1])
        time.sleep(6.5); self.assertFalse(os.path.exists(mark))
    def test_check_fails_on_failed_and_on_missing_steps(self):
        health.main(['run','good','--',sys.executable,'-c','pass'])
        self.assertEqual(health.main(['check']),0)
        self.assertEqual(health.main(['check','--expect','good']),0)
        self.assertEqual(health.main(['check','--expect','good,never_ran']),1)
        health.main(['skip','form','no board'])
        self.assertEqual(health.main(['check']),1)
        self.assertIn('not run',json.load(open(health.F))['steps']['form']['error'])
    def test_missing_program_is_recorded(self):
        self.assertEqual(health.main(['run','x','--','/no/such/program']),0)
        self.assertEqual(health.main(['check']),1)
class Fresh(unittest.TestCase):
    def test_age_from_file_name_and_empty_files_ignored(self):
        import datetime as dt,gzip
        d=tempfile.mkdtemp()
        with gzip.open(os.path.join(d,'2026-12-02_171533_ci.csv.gz'),'wt') as g: g.write(''.join(f'{i*7919%1000},{i}\n' for i in range(500)))
        with gzip.open(os.path.join(d,'2026-12-20_000000_ci.csv.gz'),'wt') as g: g.write('')
        h,f=tape_fresh.newest(d,now=dt.datetime(2026,12,3,17,15,33))
        self.assertEqual(f,'2026-12-02_171533_ci.csv.gz'); self.assertAlmostEqual(h,24,places=3)
        self.assertEqual(tape_fresh.newest(tempfile.mkdtemp()),(None,None))
class Daily(unittest.TestCase):
    def run_daily(self,board=None):
        """Run the real daily.py in a scratch engine/ with stub steps. -> (rc, scratch root)"""
        import shutil,subprocess
        root=tempfile.mkdtemp(); eng=os.path.join(root,'engine'); os.makedirs(os.path.join(eng,'cache')); os.makedirs(os.path.join(root,'papertrade'))
        here=os.path.dirname(os.path.abspath(harvest.__file__)); shutil.copy(os.path.join(here,'daily.py'),eng)
        open(os.path.join(eng,'fd_fetch.sh'),'w').write('#!/bin/sh\nexit 0\n'); os.chmod(os.path.join(eng,'fd_fetch.sh'),0o755)
        priced=[dict(eid=f'e{i}',sid='s',sport='football',lg='L',fx='a v b',ko='01-01 10:00',mid='166',spec=None,desc='Over',oid=str(i),odds=1.8,hp=.5,mp=.55,ev=1.0,src='t',line=9.5) for i in range(250)]
        for n in ('sr_football','sr_scores','hoops_sr','live_counts','live_sr_counts','grade'): open(os.path.join(eng,n+'.py'),'w').write('pass\n')
        open(os.path.join(eng,'live_sports.py'),'w').write(f'import json\njson.dump({priced!r},open("cache/priced_x.json","w"))\n')
        open(os.path.join(eng,'board.py'),'w').write('import sys\nsys.exit(1)\n')
        env=dict(os.environ,RUN_DATE='2026-12-21'); env.pop('BOARD_FILE',None)
        if board is not None:
            env['BOARD_FILE']='cache/b.json'
            if board!='missing': json.dump(board,open(os.path.join(eng,'cache','b.json'),'w'))
        r=subprocess.run([sys.executable,'-W','ignore','daily.py'],cwd=eng,env=env,capture_output=True,text=True,timeout=120)
        return r.returncode,root
    def test_no_board_is_a_failed_run_with_no_empty_snapshot(self):
        for board in ('missing',[],None):                      # None = no BOARD_FILE and its own board.py fails
            rc,root=self.run_daily(board); pt=os.path.join(root,'papertrade')
            self.assertEqual(rc,1); self.assertFalse(os.path.exists(os.path.join(pt,'2026-12-21_snapshot.json')))
            st=json.load(open(os.path.join(pt,'status.json'))); self.assertFalse(st['ok']); self.assertTrue(st['failed_steps'])
            self.assertIn('RUN FAILED',open(os.path.join(pt,'LOG.md')).read())
    def test_healthy_run_is_ok(self):
        rc,root=self.run_daily([{'eid':'e1'}]); pt=os.path.join(root,'papertrade')
        self.assertEqual(rc,0); self.assertEqual(len(json.load(open(os.path.join(pt,'2026-12-21_snapshot.json')))),250)
        self.assertTrue(json.load(open(os.path.join(pt,'status.json')))['ok'])
class Smoke(unittest.TestCase):
    def test_pipeline_modules_import_and_wrappers_parse_arguments(self):
        import board,tape_harvest                                # a missing or broken module must turn CI red
        real=harvest.main; got=[]
        harvest.main=lambda a: got.append(a) or 1
        try: rc=tape_harvest.main(['30','--out','','--board','','--budget','9'])
        finally: harvest.main=real
        self.assertEqual(rc,1); self.assertIn('--out',got[0]); self.assertTrue(got[0][got[0].index('--out')+1].startswith('cache'))
        self.assertNotIn('--board',got[0]); self.assertTrue(callable(board.main))
    def test_blocked_reply_is_not_split_into_more_requests(self):
        kw,ck,seen=client([(403,'<html>blocked</html>')])
        with self.assertRaises(sporty.FetchFailed) as cm: sporty.call('POST','x',body=[],bulk=True,**kw)
        self.assertNotIsInstance(cm.exception,sporty.TooBig); self.assertEqual(len(seen),1)
    def test_outage_stops_the_harvest_after_three_failures(self):
        n=[0]
        def call(method,url,body=None,**kw):
            if 'sportList' in url:
                return {'data':[{'id':'sr:sport:1','name':'Football','categories':[{'name':'C','tournaments':[{'id':f't{i}','name':'L','eventSize':40} for i in range(30)]}]}]}
            n[0]+=1; raise sporty.TooBig('HTTP 502')
        E,S=harvest.harvest(30,call=call,now_ms=NOW,markets={},log=lambda *a,**k:None,clock=Clock())
        self.assertIn('in a row',S['aborted']); self.assertLess(n[0],60); self.assertTrue(harvest.verdict(S))
    def test_simulated_leagues_are_not_listed_or_counted(self):
        r={'data':[{'id':'sr:sport:1','name':'Football','eventSize':50,'categories':[
            {'name':'Simulated Reality League','tournaments':[{'id':'v','name':'X SRL','eventSize':48}]},
            {'name':'England','tournaments':[{'id':'t','name':'PL','eventSize':2}]}]},
           {'id':'sr:sport:2','name':'Basketball','eventSize':9,'categories':[{'name':'Simulated Reality League','tournaments':[{'id':'w','name':'NBA SRL','eventSize':9}]}]}]}
        d=harvest.directory(r); self.assertEqual(len(d),1); self.assertEqual(d[0]['events'],2); self.assertEqual(d[0]['tournaments'],[('t',2,'England / PL')])
class Results(unittest.TestCase):
    def test_export_roundtrip_is_stable_and_feeds_the_grader(self):
        import gzip,results_store,tape_grade
        d=tempfile.mkdtemp(); tape=os.path.join(d,'t.csv.gz'); out=os.path.join(d,'res'); H=3600*1000; now=1_800_000_000_000
        with gzip.open(tape,'wt') as g:
            g.write(f'sr:match:1,football,L,a v b,{now-5*H},1,1X2,,Home,1,1.5,0.6\nsr:match:1,football,L,a v b,{now-5*H},1,1X2,,Away,3,5.0,0.2\n')
            g.write(f'sr:match:2,football,L,c v d,{now-4*H},1,1X2,,Home,1,1.5,0.6\nsr:match:3,football,L,e v f,{now+4*H},1,1X2,,Home,1,1.5,0.6\n')
        asked=[]
        def res(eid,start):
            asked.append(eid); return {'sr:match:1':dict(fh=2,fa=1,rh=2,ra=1,soccer=True,per=[(1,0),(1,1)],stats=None),'sr:match:2':None}[eid]
        tot,new=results_store.export(res,[tape],out,now,log=lambda *a:None)
        self.assertEqual((tot,new),(1,1)); self.assertEqual(sorted(asked),['sr:match:1','sr:match:2'])       # the future game is not asked for
        asked.clear()
        results_store.export(lambda e,s:'void' if e=='sr:match:2' else 1/0,[tape],out,now,log=lambda *a:None)   # stored result is not re-fetched
        self.assertEqual(asked,[]); self.assertEqual(results_store.lookup('sr:match:2',out),'void')
        r=results_store.lookup('sr:match:1',out); self.assertEqual((r['fh'],r['fa']),(2,1))
        row=dict(eid='sr:match:1',sport='football',mid='1',mdesc='1X2',spec=None,desc='Home',oid='1',odds=1.5,hp=.6)
        self.assertIs(tape_grade.settle(row,r),True)
    def test_unchanged_day_writes_identical_bytes(self):
        import results_store
        p=os.path.join(tempfile.mkdtemp(),'2026-01-01.jsonl.gz'); rows={'b':dict(eid='b',start=2,r='void'),'a':dict(eid='a',start=1,r=dict(fh=1,fa=0))}
        self.assertTrue(results_store.write_day(p,rows)); self.assertFalse(results_store.write_day(p,dict(reversed(list(rows.items())))))
        self.assertEqual(list(results_store.read_day(p)),['a','b'])
def glob_one(folder):
    import glob
    return sorted(glob.glob(os.path.join(folder,'*.jsonl.gz')))[0]
if __name__=='__main__': unittest.main()
