# Evaluate the information

**What relevant information did the scouts find, miss, correct or discard?** Apply the same standard to both versions. The outcome of any later use of the information is outside the evaluation.

## Freeze and record

Before the first search, store one [brief](../examples/brief.json) with its ID, question, scope exclusions, required topics and evidence conditions, maximum cycles and total elapsed seconds. Use the same brief across a paired comparison. Keep the original immutable.

After A2 or D1, the coordinator freezes a separate [target map](../examples/targets.json) for that cycle. Keys are the IDs of all distinct in-scope findings from the lead-in. Values are their topic IDs. Include a gap target for each still-missing topic. Two findings on one topic get two IDs. A target is a search lead, not an assertion of truth.

Save the fingerprint before expansion. Bind the returned record to it via `input_sha256`. Retain the frozen input files and fingerprint separately from the scouts' reports.

```sh
python3 vada.py examples/brief.json examples/targets.json
python3 vada.py examples/brief.json examples/targets.json examples/v2.json
```

Changes to either input invalidate a previously bound record. This equality check cannot prove when an input was saved or that a person included all findings. The coordinator checks the inventory against the actual lead-in. The examples happen to share the same inventory.

## Evaluate the handoff

Keep three records separate.

1. **Audit log.** Save the frozen brief and targets, rankings before opens, access outcomes, extracts with locators, elapsed times, and a per-finding change log. Track facts outside the handoff here, including the reason for each exclusion. Do not treat inaccessible material as support.
2. **Compact answer.** Share only the question, topic answers and cited source index. For each fact include the claim, references and limits. Preserve material disagreement. Name precise gaps. Omit duplicate retellings, unrelated context, source rankings, process chatter, recommendations and proposed actions.
3. **Review record.** For replay, combine the answer and index with the cycle metadata and audit judgments as in [1.0](../examples/v1.json) or [2.0](../examples/v2.json). The CLI prints a status summary. It does not generate a factual answer.

Judge each topic against its original `requires` text. Every topic must appear exactly once.

| State | Evidence in the answer | Gap |
|---|---|---|
| `covered` | One or more cited facts meet the requirement. Relevant exceptions and resolved differences remain visible. | null |
| `partial` | At least one cited fact, insufficient to meet the whole requirement. | Missing information |
| `conflict` | At least two cited, materially incompatible claims under comparable conditions. | Unresolved discrepancy |
| `unknown` | No supported claim. | What could not be established and why |

An unresolved disagreement leaves a gap when it prevents an answer. If the question itself asks which accounts disagree, a sourced description of both accounts can meet that narrower requirement. Absence of a counterexample does not establish a universal claim.

## Review checklist

A reviewer checks the records against the originals. Set each field to true only after checking, false for a failure or null when unverified. All six must pass for sufficiency.

| Field | Evidence to inspect |
|---|---|
| `search_protocol` | Frozen targets match the lead-in. Rankings preceded opens. No substitution. All roles, searches, time bounds and return reads are accounted for. In 2.0 both agents covered every ID independently. |
| `scope` | Each retained detail answers or materially qualifies a required topic. No silently added question or changed evidence threshold. |
| `support` | Each reference resolves to a usable source and locator that supports the claim under the stated conditions. No missing requirements marked covered. Inferences and limitations are explicit. |
| `deduplicated` | Repeated ideas and mirrors have been merged without losing independent support or important qualifications. |
| `contradictions_preserved` | All material conflicts, counterexamples, exceptions and gaps in the full record survive filtering or have a documented resolution. |
| `evidence_only` | The answer contains no verdict on which option wins, instructions for the user, prescriptions, action plans or suggested next tests. |

These checks require judgment. Python verifies supplied fields, counts and references, not the meaning of free text, real time, source quality, research independence or search history. A fabricated or mistaken positive audit can produce a false positive.

## When scouting ends

The 300-second minimum describes a timed expansion, not the sufficiency of the information. The hard deadline applies to the whole run and overrides every stage. A cycle is one complete route in the [runbook](runbook.md). Evaluate only after the same Dragonfly's return, or record an interruption. Never use changed recommendations, solution rankings, raw search volume or elapsed time as proof of coverage.

Apply these rules in order. A malformed record is rejected before classification.

| Status | Meaning and boundary |
|---|---|
| `OVER_BUDGET` | Elapsed time exceeded the hard limit. Exclude the run from claims of success. |
| `INTERRUPTED` | A required turn or expansion did not finish. Preserve the partial evidence and the reason. |
| `UNVERIFIED` | A complete cycle has a failed or missing audit judgment. Keep the reason in the audit log. No sufficiency claim. |
| `SUFFICIENT` | All required topics are covered, all six checks pass and the cycle finished within limits. End scouting even if the final pass added new information or finished exactly at a cap. |
| `LIMIT_REACHED` | Gaps remain and the last permitted cycle has finished or less than 300 seconds remain for another full expansion. End with explicit gaps. |
| `OPEN_GAPS` | A reviewed cycle has gaps and neither cap above stops it. Coverage remains incomplete. |

Only `OPEN_GAPS` is eligible for a further cycle. If no distinct in-scope leads remain, close with those open gaps. Never manufacture a search to consume time. If another cycle runs, repeat the same version under the unchanged brief and original deadline. Retain the earlier evidence and gaps, refresh the target map and keep the same roles. Record the new cycle separately. Count total wall time once, including parallel work.

## Replay fields

- `version` is the string `1.0` or `2.0`. `completed` lists finished turns in order. For 2.0 either investigator can finish first. A partial sequence may be a valid prefix. If interrupted before targets exist, use an empty map, no expansions and explicit unknowns for unanswered topics.
- `cycle` starts at 1. `prior_seconds` is the cumulative elapsed time before this cycle, initially zero. `elapsed_seconds` is the total elapsed time from the first kickoff through this cycle's close. Use a monotonic clock. Round the cumulative run totals up to whole seconds so an overrun cannot disappear. Set each new cycle's prior time to the previous close. The coordinator checks actual remaining time before dispatch, including any delay between cycles. Never start a repeat with less than 300 seconds available. The checker sees one record at a time, so verifying the previous status and timeline against earlier logs is part of the audit.
- `expansions` maps B2 or Yin and Yang separately to lists of completed rounds. Each round has its own positive duration in seconds and a unique list of all target IDs covered. Use exact monotonic time to end the expansion. For each investigator separately, round the cumulative expansion time down at each round boundary and subtract the preceding rounded boundary (initially zero). For example, at 150.7 and 299.9 seconds record 150 and 149. That is still short of 300. Never round individual durations to the nearest second. Keep precise times in the audit. Partial rounds stay in the audit log. Each expansion ends at its first completed round reaching 300 cumulative seconds. An incomplete expansion must not be listed as a completed turn.
- `answers`, `sources` and `audit` follow the tables above. Each reference ID maps to a single source locator. Keep unused sources in the audit log. The checker returns topic IDs and gap states without repeating unreviewed text. Coverage counts are reported classifications, even when the run is incomplete.

## Comparing exploration

Record these dimensions separately for the initial scout, the accumulated findings and the returning scout. Use the same scope, evidence standards and comparison set. Save a reason and a source for each judgment.

| Question | Observable measure |
|---|---|
| Was enough found? | Required topics meeting the frozen evidence standard / required topics. List gaps by ID. |
| What changed? | Distinct new facts, corrections, narrowed claims, new exceptions, contradictions and removed claims by ID. A new URL alone earns no novelty. |
| What was retained unnecessarily? | Count off-topic and redundant claims in the compact answer. Compare handoff length in words or tokens at equivalent supported coverage, stating the counting method. |
| Did filtering lose important information? | Compare against the full audit log for omitted material facts or counterevidence. List unsupported or misattributed claims after inspecting their cited passages. |
| What was missed entirely? | Only report recall against an independent reference set when one exists. Otherwise state that unknown omissions cannot be counted. |

Compare distinct claims under equivalent conditions. Keep retrieval volume, elapsed time, investigator count and context read separate from output quality. Do not reward verbosity, forced disagreement or a shorter answer that loses support. No validated aggregate fitness score is claimed.
