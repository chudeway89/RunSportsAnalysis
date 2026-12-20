# Step health for the scheduled workflow. Every pipeline step runs through this wrapper, so a failure is RECORDED
# (papertrade/health.json, shown in JOURNAL.md) and still lets the later steps run; the last workflow step then
# calls `health.py check`, which turns the run red if anything failed.  Before Nov 21 steps ended in
# `|| echo "... (non-fatal)"`, which hid a crash in tape_grade.py for 16 days.
#   python3 health.py reset
#   python3 health.py run <name> [--timeout SEC] -- <command ...>
#   python3 health.py skip <name> <reason ...>          record a step that could not run as FAILED
#   python3 health.py check [--expect a,b,c]            also fails when an expected step left no record
#
# Dec 21 2026: a step runs in its own process group.  On timeout the WHOLE group is killed, and leftover children are
# killed when the step ends.  Before this, a grandchild that outlived its parent (board.py under `sh -c` in daily.py)
# kept the stderr pipe open, so a step that had already failed in 61 minutes was recorded as a 90-minute timeout, and
# its stderr (the only place the rate-limit messages were printed) was thrown away.  stderr now streams to the log as
# it is produced and its last lines are kept for health.json.
import sys,os,json,time,signal,subprocess,threading,collections,datetime as dt
HERE=os.path.dirname(os.path.abspath(__file__)); F=os.path.join(HERE,'..','papertrade','health.json')
def load():
    try: return json.load(open(F))
    except Exception: return {'steps':{}}
def save(h):
    os.makedirs(os.path.dirname(F),exist_ok=True)
    json.dump(h,open(F+'.tmp','w'),indent=1); os.replace(F+'.tmp',F)
def kill_group(pid,sig=signal.SIGKILL):
    try: os.killpg(pid,sig)
    except (ProcessLookupError,PermissionError,OSError): pass
def run_step(cmd,timeout=None):
    """Run cmd in its own process group. Returns (rc, last stderr lines, seconds). rc 124 = timed out, 127 = not started."""
    t0=time.time(); tail=collections.deque(maxlen=12)
    try: p=subprocess.Popen(cmd,stderr=subprocess.PIPE,text=True,errors='replace',start_new_session=True)
    except Exception as ex: return 127,[repr(ex)],time.time()-t0
    def pump():
        try:
            for line in p.stderr:
                sys.stderr.write(line); sys.stderr.flush()
                if line.strip(): tail.append(line.rstrip())
        except Exception: pass
    th=threading.Thread(target=pump,daemon=True); th.start()
    try: rc=p.wait(timeout=timeout); timed_out=False
    except subprocess.TimeoutExpired:
        timed_out=True; kill_group(p.pid,signal.SIGTERM); time.sleep(2); kill_group(p.pid); rc=124
        try: p.wait(timeout=10)
        except Exception: pass
    kill_group(p.pid)                 # nothing a step started may outlive it (and hold the pipe or keep calling the API)
    th.join(timeout=5)
    lines=list(tail)
    if timed_out: lines.append(f'timeout after {timeout:.0f}s')
    return rc,lines,time.time()-t0
def record(name,rc,err,seconds):
    h=load(); h.setdefault('steps',{})[name]=dict(ok=rc==0,rc=rc,seconds=round(seconds,1),error=err[:500]); save(h)
def main(a):
    if not a: print(__doc__ or 'usage: health.py reset|run|skip|check'); return 2
    if a[0]=='reset':
        save({'started':dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d %H:%M'),'steps':{}}); return 0
    if a[0]=='check':
        expect=[]
        if '--expect' in a: expect=[x for x in a[a.index('--expect')+1].split(',') if x]
        h=load(); steps=h.get('steps',{}); bad=[k for k,v in steps.items() if not v.get('ok')]
        for k,v in steps.items(): print(f"{'ok  ' if v.get('ok') else 'FAIL'} {k:22} {v.get('seconds',0):6.0f}s {v.get('error','')[:300]}")
        for k in expect:
            if k not in steps: print(f"FAIL {k:22}      - never ran (no record in health.json)"); bad.append(k)
        return 1 if bad else 0
    if a[0]=='skip':
        record(a[1],125,'not run: '+' '.join(a[2:]),0.0); print(f"[health] {a[1]}: FAILED (not run: {' '.join(a[2:])})",flush=True); return 0
    if a[0]=='run':
        name=a[1]; rest=a[2:]; timeout=None
        if rest and rest[0]=='--timeout': timeout=float(rest[1]); rest=rest[2:]
        if rest and rest[0]=='--': rest=rest[1:]
        rc,lines,sec=run_step(rest,timeout)
        err=' | '.join(lines[-4:]) if rc else ''
        record(name,rc,err,sec)
        print(f"[health] {name}: {'ok' if rc==0 else 'FAILED rc='+str(rc)} in {sec:.0f}s",flush=True)
        return 0      # never stop the pipeline here; `check` fails the run at the end
    return 2
if __name__=='__main__': sys.exit(main(sys.argv[1:]))
