# Shared SportyBet client for the scheduled pipeline: ONE request in flight, a minimum gap between requests, and a
# real answer to the rate-limit reply.  SportyBet answers "slow down" with HTTP 200 and
#   {"bizCode":19411,"innerMsg":"Rate Limit Exceeded", ...}          (no 429, no Retry-After)
# which the old harvesters read as "no events" (Dec 3-20 2026: 18 days with an empty tape and green runs).
# Rules here: a 19411 is never data, an unreadable reply is never "empty", and every wait is bounded by a deadline.
#   call('GET', url)                -> parsed JSON dict with bizCode 10000
#   call('POST', url, body=[...])   -> same
# Raises RateLimited (still limited after the retries), TooBig (HTTP 5xx / curl timeout on a bulk request: ask for
# less), FetchFailed (anything else), DeadlineExceeded (the caller's time budget is spent).
import json,os,random,subprocess,threading,time
UA=['-A','Mozilla/5.0 (Linux; Android 12; SM-G991B)','-H','Accept: application/json',
    '-H','Origin: https://www.sportybet.com','-H','Referer: https://www.sportybet.com/ng/',
    '-H','X-Requested-With: XMLHttpRequest']
BASE='https://www.sportybet.com/api/ng/'
class FetchFailed(Exception): pass
class RateLimited(FetchFailed): pass
class TooBig(FetchFailed): pass
class DeadlineExceeded(FetchFailed): pass
class Pacer:
    """Minimum gap between requests, shared by every caller in the process.  The gap grows by half after every
    rate-limit reply (the API lengthens its penalty when it keeps being asked) and never shrinks during a run."""
    def __init__(self,gap=None,max_gap=12.0,clock=time.monotonic,sleep=time.sleep):
        self.gap=float(os.environ.get('SPORTY_PACE','4')) if gap is None else float(gap)
        self.max_gap=max_gap; self.clock=clock; self.sleep=sleep; self.last=None; self.lock=threading.Lock()
        self.requests=0; self.limited=0
    def wait(self):
        with self.lock:
            if self.last is not None:
                d=self.gap-(self.clock()-self.last)
                if d>0: self.sleep(d)
            self.last=self.clock(); self.requests+=1
    def slow_down(self):
        self.limited+=1; self.gap=min(self.gap*1.5,self.max_gap)
PACER=Pacer()
def _curl(method,url,body=None,timeout=90):
    """One HTTP request through curl.  Returns (http_status or 0, text).  Never raises."""
    cmd=['curl','-s','-m',str(int(timeout)),'-w','\n%{http_code}']+UA
    if method=='POST': cmd+=['-X','POST','-H','Content-Type: application/json','--data-binary','@-']
    try:
        r=subprocess.run(cmd+[url],input=(json.dumps(body) if method=='POST' else None),capture_output=True,text=True,timeout=timeout+15)
        text,_,code=r.stdout.rpartition('\n')
        return (int(code) if code.strip().isdigit() else 0),text
    except Exception as ex:
        return 0,repr(ex)
def parse(text):
    try:
        d,_=json.JSONDecoder().raw_decode(text.lstrip()); return d if isinstance(d,dict) else None
    except Exception: return None
def is_limited(d): return isinstance(d,dict) and str(d.get('bizCode'))=='19411'
def call(method,url,body=None,deadline=None,tries=5,timeout=90,bulk=False,pacer=None,transport=None,sleep=time.sleep,clock=time.monotonic):
    """deadline = value of clock() after which we stop waiting.  bulk=True: an HTTP 5xx or a timeout means the
    request asked for too much (raise TooBig at once, so the caller can split it) instead of being retried."""
    pacer=pacer or PACER; transport=transport or _curl; last='no attempt'
    if not url.startswith('http'): url=BASE+url
    for k in range(tries):
        if deadline is not None and clock()>=deadline: raise DeadlineExceeded(f'deadline reached before request ({last})')
        pacer.wait()
        status,text=transport(method,url,body,timeout)
        d=parse(text)
        if is_limited(d):
            pacer.slow_down(); last='rate limited (bizCode 19411)'
            pause=min(20*2**k,160)*(1+0.25*random.random())
            if deadline is not None and clock()+pause>=deadline: raise RateLimited(f'{last}; no time left to wait {pause:.0f}s')
            print(f'[sporty] {last}; waiting {pause:.0f}s (gap now {pacer.gap:.1f}s)',flush=True)
            sleep(pause); continue
        if d is not None and status in (200,0) and str(d.get('bizCode'))=='10000': return d
        last=f'HTTP {status}, bizCode {d.get("bizCode") if d else None}, {len(text)} bytes: {text[:120]!r}'
        if bulk and (status>=500 or status==0): raise TooBig(last)     # only a server error or a timeout means 'ask for less'
        if status in (401,403,429): raise FetchFailed(last)            # blocked: repeating it only makes it worse
        if d is not None and status and status<500 and str(d.get('bizCode')) not in ('None','10000'):
            raise FetchFailed(last)            # a definite answer that is not success (bad parameters): do not repeat it
        pause=min(5*2**k,60)
        if deadline is not None and clock()+pause>=deadline: raise FetchFailed(f'{last}; no time left to retry')
        print(f'[sporty] {last}; retry in {pause}s',flush=True); sleep(pause)
    if 'rate limited' in last: raise RateLimited(f'{last} after {tries} tries')
    raise FetchFailed(f'{last} after {tries} tries')
