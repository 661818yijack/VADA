# VADA v0.1

**Virus-Attacked Dragonfly Algorithm** is an experimental two-agent search workflow. Its question is simple. When would another search change the next action?

Agent A (the host) investigates a short list against the whole problem. Agent B (the virus) turns individual findings into separate searches. A reads the accumulated results and repeats the original short search. A coordinator compares what changed. The animal names describe software roles.

## Try it

1. Copy [the research brief](examples/brief.md) and define decisions before searching.
2. Follow the [agent prompts and sequence](docs/runbook.md). Keep two persistent contexts and a shared evidence record. The pilot used manually triggered turns.
3. Use the [example handoff](examples/handoff.json) and run `python3 vada.py examples/handoff.json`. The local check reports a suggested next action from supplied judgments. It does not browse, verify claims or call a model.
4. Run `python3 verify.py` with Python 3.10+ to replay the saved reports and test the checks. No keys or packages required. Download the HTML files and open them locally.

## What happened in the two pilots?

| Case | Timed B turn | Ranked entries | Opens | Usable | A’s return |
|---|---:|---:|---:|---:|---|
| [Two portraits to an album](album/VADA-v0.1.html) | 317 s | 125 | 75 | 74 | No material change identified. Prototype next. |
| [US$10M solo company](solo/VADA-Five-Hunts.html) | 304 s | 96 | 60 | 53 | Two new routes. Single-cycle budget reached. |

Both rows count B₂ only, including repeat documents. Each pilot completed three adaptive rounds. At least five minutes applies to one adaptive turn, with a time check after every completed round.

In the album pilot, an evaluation guide ranked ninth overall and first under a focused finding. In the company pilot, a second shortlist changed the options without proving any exact historical match. Neither pilot established when exploration is objectively complete. A shared history can also anchor agents to the same evidence.

**The business score is a historical comparison.** It assigns points for particular types of evidence. The 49 and 42 point portfolios illustrate sensitivity to selection. They establish neither a superior portfolio nor VADA's reliability. VADA has no validated fitness function.

## Research archive

- [Data guide and corrections](docs/data.md)
- [Album prompts](album/prompts.py), [discovery records](album/discovery.json), [ranked evidence](album/Dragonfly-B2-scouting.csv), [timing](album/audit.json)
- [Business prompts](solo/prompts.md), [all rankings](solo/rankings.json), [host return](solo/A3.md), [score matrix](solo/scores.csv)
- [Original comparison protocol](solo/protocol.txt) and [historic rubric](solo/rules.txt)

The included evidence consists of links, metadata and research notes. External material remains with its publishers. No personal photographs are included. The two studies use different scopes and budgets.
