# Panel brief (24 Dec 2026)

You are one analyst on a four-person panel reviewing a sports-betting record. Be rigorous and sceptical; the owner has
been losing and wants the truth, not comfort. Work only on this machine. NO network calls of any kind (no web, no
sportybet.com, no Sportradar). Do not edit, commit or push anything in /home/user/gsley. Write your scripts and outputs
only under /tmp/claude-0/s/784170686283/scratchpad/panel/<your-name>/ . Python 3 with pandas, numpy, scipy is installed.
Keep each script's run time under about a minute (the tables are in parquet; load only the columns you need).

## Data
1. /home/user/gsley/engine/cache/panel/outcomes.parquet : 5,550,826 settled outcomes, 22,251 fixtures, kick-offs
   12 Oct - 24 Dec 2026 (no prices stored 3-20 Dec). This is EVERY outcome of every score-settleable market on the
   bookmaker's (SportyBet Nigeria) pre-match board: no selection by us. Columns: eid (fixture), sport, lg
   ("Country / League"), fx, start (ms), day, mid (market id), mdesc (market name), spec (line, e.g. total=2.5, hcp=-1),
   desc (outcome name), oid, odds (decimal, earliest stored pre-match price), hp (the bookmaker's own probability for
   that outcome, roughly fair: odds*hp is about 0.92-0.96), ret (return per 1 staked: odds if won, 1.0 if void, 0 if
   lost; quarter lines can give halves), res (W/L/V/Q), score ("h:a", football = 90 minutes), ht (half-time score).
2. /home/user/gsley/papertrade/legs.jsonl : the 6,132 selections we actually put on tickets (key = "eid|mid|spec|oid",
   first_code, posted = DATE first seen, ko (ms), sport, lg, fx, mid, spec, pick, odds, hp, res W/L/V/blank, score).
   /home/user/gsley/papertrade/ticket_ledger.jsonl : 530 tickets (code, day, label, legs, W, L, V, P, status WON/DEAD,
   ret). /home/user/gsley/papertrade/tickets.txt : code, date, label. forecasts.jsonl: our own probability per leg
   since 15 Dec.
3. Existing reports you may read (do not trust blindly): /home/user/gsley/papertrade/TAPE.md, LEARNED.md, SCORECARD.md,
   CLASSES.md, IDEAS.md and /home/user/gsley/CLAUDE.md section 4. Engine code: /home/user/gsley/engine/.

## What is already known (do not just repeat it)
- Betting every outcome blind loses the margin: football -4% under 1.30, -7% at 1.30-1.59, -8% at 1.60-2.19, -13% at
  2.20-3.99, -28% at 4.00+. One of 674 market x side slices passed a both-halves test (noise level).
- Recent goals/results form adds nothing to the football price (weight -0.01, 3,825 fixtures); a little in basketball
  (b +0.10, z 2.3).
- Tonight's audit: the scorecard's "+6pp edge on our legs" used a 'clean price' filter (0.88 <= hp*odds <= 1.0) on
  ledger prices that were sometimes recorded after the result. Re-priced from the independent tape with NO filter:
  2,744 legs, won 71.6% v 71.1% expected (+0.4pp, t 0.6), singles return -3.4% +-2.4. Script: engine/audit_edge.py.

## Standards (binding)
- Judge by return and by (win - hp), never by win rate alone. Cluster standard errors by fixture (eid) or by day:
  outcomes of one fixture, and fixtures of one day, are not independent.
- Count how many slices/ideas you tested. With N tests, expect N*0.05 false hits at p<0.05; use a Bonferroni or
  Benjamini-Hochberg correction, or a train/test split by time (e.g. train to 15 Nov, test after). A finding counts
  only if it survives that. Report the ones that failed too.
- Voids: ret == 1.0 (stake back). Football scores are 90 minutes.
- State effect sizes with intervals, sample sizes (outcomes AND fixtures AND days), and what would change your mind.

## Deliverable
Return a report under 700 words: (1) your 3-6 most important findings, each with the numbers, the test that it
survived (or failed), and a confidence level (established / likely / suggestive / noise); (2) concrete, practical
consequences for how the owner should bet (markets, price ranges, ticket shape, what to stop doing); (3) data gaps that
limit your conclusions; (4) the path of the script(s) that reproduce your main numbers. Plain language; define any
jargon you use; no hype.
