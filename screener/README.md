# Standalone ten-step football screener

This folder runs the screening method on its own. It imports nothing from `engine/`, reads nothing from
`papertrade/`, applies none of the rules in `CLAUDE.md`, and never posts a ticket. It needs only Python 3 and `curl`.

## Run it

```
python3 screener/run.py --hours 48          # screen every football fixture of the next 48 hours
python3 screener/grade.py                   # after the matches: settle all past screens
python3 -m unittest discover -s screener/tests
```

Each run writes `screener/out/<UTC date>/`:

| File | Content |
|---|---|
| `report.md` | The funnel, the final list, the check against the odds, the rest of the shortlist |
| `final.csv`, `shortlist.csv` | The same lists with every criterion and the SportyBet identifiers |
| `all_scored.csv.gz` | Every scored selection, including the ones eliminated and why |
| `picks.json` | The ranked selections that `grade.py` settles later |

`grade.py` writes `screener/out/RESULTS.md`: win rate against the win rate the price implied, and the return of a
flat stake, by stage, by score band and by day.

## How each step is implemented

| Step | Implementation |
|---|---|
| 1. Collect fixtures | SportyBet's upcoming football list, all pages. Simulated matches are skipped; nothing else is. |
| 2. Head-to-head | Sportradar: the last six meetings. Shrunk towards the form figure when there are few. |
| 3. League standings | Sportradar season table: goals for and against per game, home and away splits, turned into a probability. Positions are shown in the output. |
| 4. Current form | Both teams' last 5 and last 10 matches, equal weight. |
| 5. Home and away | The home team's last 8 home matches and the away team's last 8 away matches. |
| 6. Goals | Scoring and conceding averages of the last 10 matches, turned into a probability. |
| 7. Team news and motivation | Automatic part: rest days and matches in the last 10 days. Injuries, suspensions and motivation are not in any free feed, so they come from `news.json` (below). |
| 8. Narrow down | Drops selections with too few matches, with neither head-to-head nor a table, with odds under `--min-odds` (1.20), or vetoed in `news.json`. Then keeps the best selection per fixture and the top 40. |
| 9. Score and rank | Form 30%, home/away 20%, head-to-head 15%, standings 15%, goals 15%, availability 5%. Top 20. |
| 10. Final verification | Each score is set beside the odds and the bookmaker's probability; the report counts where they disagree and gives the chance of all picks winning together. |

Six selections are scored per fixture: home win, away win, Over 1.5, Over 2.5, Under 2.5 and both teams to score.
Every criterion is an estimate from 0 to 100 that the selection wins, so the weighted score can be compared
directly with the probability in the price.

## Team news (`screener/news.json`, optional)

```json
{
  "Fulham v Brentford": {"note": "Home striker suspended", "adj": {"HOME": -20, "O25": -10}},
  "sr:match:72221484": {"veto": true, "note": "Date conflict"}
}
```

The key is the fixture as printed in the report, or the SportyBet event id. `adj` moves the availability criterion
of a selection by that many points (it carries 5% of the score). `veto` removes the fixture.

## Limits

- Step 7 is only as good as the news file. Without it the availability criterion is rest and congestion alone.
- Cup ties and season openers have no usable table; the other weights are scaled up for them.
- The weights are the stated ones, not fitted. `grade.py` exists to show whether they earn their place.
- A scheduled run needs a workflow file on the repository's default branch; this branch does not add one.
