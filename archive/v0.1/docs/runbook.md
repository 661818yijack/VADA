# Running the v0.1 experiment

Start from one resolved objective. The coordinator freezes the decision list, the evidence needed per decision, exclusions, time limit and maximum cycles. Both pilots allowed one adaptive cycle. Do not add a requirement after seeing the answer without marking the change.

| Turn | Actor | Input | Work |
|---|---|---|---|
| A1 | Host | Brief | One pass |
| B1 | Second agent | Brief and A1 | Read A1, one pass |
| A2 | Same host | B1 | Read B1, one pass |
| B2 | Same second agent | All findings through A2 | Timed expansion |
| A3 | Same host | Full accumulated record | Read B2, one pass |

Use separate persistent agent contexts. Wait for completion before each handoff. B1 and A2 reproduce the exploratory lead-in. The asymmetric part is B2 followed by A3. Keep the evidence from earlier turns available even when the current top five change.

## Shared prompt for a simple pass

> Read the attached prior turn, if present. For the frozen brief, search listings for relevant sources. Before opening articles rank at least eight distinct documents. Give 0–3 each for relevance, reliability for this claim and actionable detail. Sort by total, relevance and remaining decision coverage. Record any residual tie order. Send the frozen ranking with URLs and scores to the coordinator. Open only the first five. Log blocked or irrelevant pages without replacement. State what each document supports, limits, gaps, sufficiency per decision and the smallest next test. Keep source claims separate from proposed actions.

## Replace the simple pass for B2

> Start an elapsed timer after reading the handoff. Group accumulated findings, preserving provenance, contradictory evidence and gaps. Freeze the group list. For each group perform the shared search procedure, saving its ranking before opens. Keep findings discovered mid-round for the next round. After every group is complete, deduplicate and map changes. If elapsed time is under 300 seconds, reclassify and do another full round of fresh searches. Otherwise hand back the complete ledger and merged findings. Do not idle to fill the budget. Record incomplete work if an external limit interrupts.

## Return to A3

> Read all the rankings, findings, blocked sources and limitations from B2. Repeat the original simple pass with the original objective. No nested loops or time minimum.

## Coordinator review

Compare the last two outputs and the retained archive. Record new sources, factual corrections, new alternatives, changed feasibility, changed decisions and changes in the next action separately. A duplicate URL or a high score cannot establish convergence. For every open material gap state whether a source, an experiment, implementation or a person can resolve it.

The HALT proposal requires no material gain, no newly resolved decision, no change of next action and no remaining material research gap. Mark interrupted or unreviewed work conditional. A hard cap can end a run even if the proposal fails. The CLI operationalizes this review after human or model classification. It was added for replay and did not orchestrate the historical pilots.
