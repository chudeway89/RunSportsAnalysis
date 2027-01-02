# One decision pipeline for every market (`engine/quant`)

Added 2 Jan 2027. It applies the statistics guides the project was rebuilt around (price as probability, edge against
cost and error, proof by result minus price, fractional Kelly, monitoring) and the first-principles guide (facts against
assumptions, test the key belief cheaply) to any market, not only to SportyBet.

## What it does
`python3 -m quant.agent '<task>'` (from `engine/`) takes a task as JSON fields or as plain text and:

1. **Names the market** from the fields and words of the task: sports betting, prediction market, shares, currencies or
   crypto. A close second is reported so the market can be confirmed. `"domain": "..."` forces one.
2. **Reduces the position to four numbers** whatever the market: what is won per 1 at risk (`b`), what is paid whatever
   happens (`cost`), the market's own probability (`base`) and ours (`p`).

| Market | `b` | Cost | Market probability (base rate) |
|---|---|---|---|
| Sports betting | odds − 1 | the margin, already inside the odds | house probability, or the book with the overround removed |
| Prediction market | (1 − ask − fee) / (ask + fee) | fee and half the spread | middle of bid and ask, or outcome asks made to add up to 100% |
| Shares, currencies, crypto | distance to target / distance to stop | spread, commission, slippage, financing, as a share of the stop | stop / (stop + target): a price with no drift |

3. **Walks five steps:** Price → Probability → Edge → Evidence → Size, and prints each with its numbers.
4. **Returns a verdict:**

| Verdict | When | Stake |
|---|---|---|
| NO TRADE YET | no market, no price, or no probability with a named reason | none |
| SKIP | edge at or below zero, edge inside our own error, or (sports) more than 15 points above the house | none |
| PAPER TRADE | edge clears cost and error, but no record proves this kind of trade (evidence level 0–1) | none; log it |
| SMALL | the record shows a profit, t below the bar (level 2) | quarter Kelly, at most 0.5% (0.25% in trading) |
| TRADE | result minus price at t ≥ 3 (level 3), or that plus the later half and closing prices (level 4) | quarter Kelly (half at level 4) under the position cap |

5. **Lists what is assumed and not checked,** and the cheapest test of the belief the plan rests on.

## Where we stand
Only sports betting has a record here, and it shows no edge (`papertrade/SCORECARD.md`). In every other market the agent
has nothing to grade, so its strongest answer is PAPER TRADE until a record of logged forecasts and prices exists. The
caps in `domains.py` are starting values from the guides and from `CLAUDE.md` section 5; they are limits, not targets.

## What was left out on purpose
Order-book execution (slicing, fill status, latency) and exchange-specific settings: nothing here places orders.
Gradient boosting and input-drift checks: the 24 Dec panel found that a model of the house price plus features does not
beat the house price, so there is no model of ours to calibrate or to watch for drift yet. `core.psi` is there for the
day one exists.

## Files
- `engine/quant/core.py`: the statistics (overround, break-even, Kelly, t with clustering, trades needed, evidence
  level, CUSUM, Brier and skill, calibration, Poisson grid with the Dixon–Coles correction, Elo, digital option,
  bankroll replay with a fixed seed).
- `engine/quant/domains.py`: per market, how to recognise it, how to frame it, its rules and caps.
- `engine/quant/agent.py`: identification, the five steps, the verdict, the report.
- `engine/tests/test_quant.py`: every formula checked against the worked numbers in the guides.
- `.claude/agents/market-analyst.md`: the research-side instructions for a Claude subagent that uses the pipeline.
