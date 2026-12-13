# Standalone ten-step screener (football and basketball)

This folder runs the screening method on its own. It imports nothing from `engine/`, reads nothing from
`papertrade/` and applies none of the rules in `CLAUDE.md`. It needs only Python 3 and `curl`.

## Commands

```
python3 screener/run.py --sport football --hours 24     # screen the next 24 hours
python3 screener/run.py --sport basketball --hours 24
python3 screener/post.py <picks.json> core 1,2,3,5      # booking code for ranked picks; verified, self-repairing
python3 screener/grade.py                               # settle all screens and tickets -> out/RESULTS.md
python3 screener/learn.py                               # learn from the settled history -> learned.json
python3 -m unittest discover -s screener/tests
```

Each screen writes `screener/out/<UTC date>_<HHMM>_<sport>/`:

| File | Content |
|---|---|
| `report.md` | The funnel, the final list, the check against the odds, the rest of the shortlist |
| `final.csv`, `shortlist.csv` | The same lists with every criterion and the SportyBet identifiers |
| `all_scored.csv.gz` | Every scored selection, including the ones eliminated and why (this is what `learn.py` reads) |
| `picks.json` | The final list and shortlist that `grade.py` settles and `post.py` books |
| `ticket.md`, `tickets.json` | Codes created by `post.py` |

Shared files: `out/RESULTS.md`, `out/LEARNED.md`, `out/results.json` (every final score seen) and `learned.json`.

## How each step is implemented

| Step | Implementation |
|---|---|
| 1. Collect fixtures | SportyBet's upcoming list with prices. When it is rate-limited, Sportradar's daily schedule, with prices fetched one fixture at a time for the `--price-top` strongest by statistics. Basketball always uses the second route. |
| 2. Head-to-head | The last six meetings, shrunk towards the form figure when there are few. |
| 3. League standings | Season table: scoring for and against per game, home and away splits, turned into a probability. |
| 4. Current form | Both teams' last 5 and last 10 matches, equal weight. |
| 5. Home and away | The home team's last 8 home matches and the away team's last 8 away matches. |
| 6. Goals | Scoring and conceding averages of the last 10 matches, turned into a probability. |
| 7. Team news | Rest days, matches in the last 10 days, and injured or suspended players from Sportradar where the league is covered (the larger leagues only). `news.json` adds anything else by hand. |
| 8. Narrow down | Eliminations listed below, then a shortlist of 40. |
| 9. Score and rank | Form 30%, home/away 20%, head-to-head 15%, standings 15%, goals 15%, availability 5%. Top 20, with concentration caps. |
| 10. Final verification | Each score is set beside the odds and the bookmaker's probability; the report gives the chance of all picks winning together. |

Football selections: home win, away win, Over 1.5, Over 2.5, Under 2.5, both teams to score. Basketball: home or
away winner including overtime, with a points-margin model in place of the goals model. Every criterion is an
estimate from 0 to 100 that the selection wins, so the score can be compared directly with the price.

## Eliminations at step 8

| Dropped when | Option to change it |
|---|---|
| Vetoed in `news.json` | – |
| Women's, youth, reserve or friendly fixture | `--keep-side-classes` |
| Fewer than six recent matches for a team | – |
| No league table (cup tie or new season) | `--allow-no-table` |
| Odds under 1.20 | `--min-odds`, `--max-odds` |
| Score more than 15 points above the price (usually missing information) | `--max-gap` |
| Score more than 10 points below the price | `--min-support` |
| Selection type that has lost against the price, once learned | – |

## Concentration caps at step 9

One selection per fixture; at most 40% of a list from one selection type (`--max-type-share`, football only); at
most two picks from one league (`--max-per-league`). Without the type cap the list fills with Over 1.5, which is
one bet on a high-scoring day counted many times.

## Learning

`learn.py` settles every selection ever scored and fits, per sport,
`result = price + sum of b x (criterion - price)`, with errors clustered by fixture. It also measures each
selection type against its price. A value is used only when it is learned: at least 400 fixtures (300 for a
selection type), three standard errors from zero and the same sign in both halves of the history; learned values
are shrunk by sample size. `run.py` then shows a "learned p" for every pick and ranks by it. Until something is
learned, learned p equals the price and the ranking stays on the fixed weights. `out/LEARNED.md` shows every
estimate, learned or not.

## Team news file (`screener/news.json`, optional)

```json
{
  "Fulham v Brentford": {"note": "Home striker suspended", "adj": {"HOME": -20, "O25": -10}},
  "sr:match:72221484": {"veto": true, "note": "Date conflict"}
}
```

## Schedule

`.github/workflows/screener.yml` screens both sports twice a day, settles and learns, and commits the output. It
posts no tickets. GitHub runs schedules only from the default branch, so it starts when this branch is merged.

## Limits that remain

- Injuries and suspensions are counted, not weighed: the feed does not say how important a player is, and it
  covers only the larger leagues. Motivation is not measured at all.
- Basketball scores only the match winner, and its margin spread (12 points) is a fixed assumption.
- The fixed weights are the stated ones. Whether any of them earns its place is what `learn.py` measures.
- Kick-off times are UTC.
