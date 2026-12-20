# VADA · Virus-Attacked Dragonfly Algorithm

**Collect enough relevant information to answer a bounded question. Keep unnecessary context out of the handoff.**

VADA scouts. It reports what the evidence supports, where it disagrees, what limits apply and what remains unknown. It does not choose an option, recommend a design, propose actions or plan implementation.

## VADA 3.0 · Context workflow

Start with **04** and follow the evidence through **03 → 02 → 01**. Each page is a standalone design with a flow diagram and an offline H7 example. To navigate between pages locally, keep all four HTML files in the same folder. The examples use illustrative records and make no live queries.

| Dragonfly | Question | Output |
| --- | --- | --- |
| [04 · Context Discovery](dragonfly-04-context-discovery.html) | What do we already have? | Local inventory, original passages and missing sources |
| [03 · Context Reliability](dragonfly-03-context-reliability.html) | Can we trust it here and now? | Findings with verification outcomes, dates and environments |
| [02 · Context Relevance](dragonfly-02-context-relevance.html) | Which question does each finding answer? | Scores and unresolved pairs |
| [01 · Context Sufficiency](dragonfly-01-context-sufficiency.html) | Do we have enough evidence? | Stop reasons or unanswered questions for another hunt |

New evidence from a hunt goes through Reliability and Relevance before it counts toward coverage. In the H7 examples, the harness warns about possible prior submissions, including deliberate duplicate tests. It never waits for approval or blocks the test.

### 04 · Context Discovery

Use [Context Discovery](dragonfly-04-context-discovery.html) to trace an H7 correction back to an earlier rule and a missing reference. The design adapts [EJJ Context Discovery v0.3](https://github.com/ejacklab/ejj-context-discovery/tree/7caba56fb3637e5a03daa09d8f8dae52e4416123). Start with the request and existing decisions (L0), inspect direct sources (L1), then follow named local dependencies (L2). Keep proposals separate from confirmed decisions.

```mermaid
flowchart TD
    A["01 · Prepare local sources and inventory"] --> B["02 · Check sources, extraction and references"]
    B --> C{"Reachable gap and budget left?"}
    C -->|Yes| D["03 · Read the missing passage or dependency"]
    D --> E["Record evidence or failed lookup"]
    E --> B
    C -->|No| F["Return inventory and any gaps"]
```

### 03 · Context Reliability · ChronoFly v2 · 时空蜻蜓

Use [Context Reliability](dragonfly-03-context-reliability.html) to check whether evidence of log access applies to a specific LabOps agent session.

1. **Source verification** — Check time (时间) and environment (空间) first. Then assess provenance, authority and motivation.
2. **Evidence verification** — Test claim support, citation alignment and contradictions before deciding whether to abstain.

```mermaid
flowchart TD
    A["01 · Preparation"] --> B["02 · Review time and environment"]
    B -->|Applicable| C["Review source"]
    C -->|Passed| D["Review evidence and assess abstention"]
    D -->|Decisive| E["Confirmed or rejected"]
    B & C & D -->|Unresolved| F{"Budget left?"}
    F -->|Yes| G["03 · Targeted hunt"]
    G -->|New evidence in time| B
    F -->|No| H["Unverified"]
    G -->|No gain or time expired| H
```

A mismatch alone leaves the claim unresolved. Rejection requires applicable evidence that contradicts it.

### 02 · Context Relevance

Use [Context Relevance](dragonfly-02-context-relevance.html) to score six H7 findings against two questions.

Each virus takes one question and reviews every finding. Score direct answers **2**, useful partial information **1** and unrelated findings **0**. A pending judgment **?** calls for missing context. The demo uses the highest completed score per row once all its questions are scored.

```mermaid
flowchart TD
    A["01 · Prepare questions and findings"] --> B["02 · Review each question independently"]
    B --> C{"Any uncertain pairs?"}
    C -->|Yes| D["03 · Hunt for missing context"]
    D -->|New verified context| B
    D -->|No progress or time expired| F["Return matrix with pending pairs"]
    C -->|No| E["Return the relevance matrix"]
```

### 01 · Context Sufficiency

Use [Context Sufficiency](dragonfly-01-context-sufficiency.html) to test when another hunt is useful.

One agent checks three conditions. Preparation runs once. Review and Hunting form a loop.

```mermaid
flowchart TD
    A["01 · Preparation"] --> B["02 · Review"]
    B --> C{"Stop condition met?"}
    C -->|No| D["03 · Hunt remaining gaps"]
    D --> B
    C -->|Yes| E["Report evidence and open gaps"]
```

- **Coverage** · Stop when all required facts are supported, even before the first hunt.
- **Novelty** · Stop when a completed hunt adds no material information.
- **Budget** · Stop immediately when time runs out, including during a hunt. The example uses 20 minutes as a maximum.

Only coverage establishes sufficiency. The interactive example simulates the review logic. The Python checker below covers versions 1.0 and 2.0.

## Scouting workflows

| Workflow | What happens between the first and last scout |
|---|---|
| [1.0 · Original sequence](docs/runbook.md#vada-10) | A second agent repeats the broad search. Dragonfly repeats it too. The second agent then expands individual findings. |
| [2.0 · Yin and Yang](docs/runbook.md#vada-20) | Ah Yin looks for corroboration and Ah Yang looks for counterevidence for each initial finding, independently and in parallel. |

In both versions the **same Dragonfly reads the complete accumulated evidence and scouts the original question again**. The final handoff contains the relevant findings. An audit log preserves the search history, exclusions and reasons for revisions.

## Run a scout

1. Freeze the factual question, required evidence, exclusions and limits using the [brief example](examples/brief.json).
2. Use the [role prompts and sequence](docs/runbook.md). The coordinator supplies the agents, search access, timer and shared records.
3. Apply the [evaluation and stop rules](docs/evaluation.md). Read the [worked example](examples/notes.md) to see how a reprint, an exception and a correction are handled.

## Replay a classified record

With Python 3.10+ and no dependencies, run these commands from the repository root.

```sh
python3 vada.py examples/brief.json examples/targets.json examples/v1.json
python3 vada.py examples/brief.json examples/targets.json examples/v2.json
python3 verify.py
```

The first synthetic record has an unresolved conflict at the cycle cap. The second includes a clarifying source. Their different statuses reflect those inputs. The checker validates structure and applies stopping rules to supplied judgments. It cannot browse, run agents, verify a source or determine semantic relevance. Exit zero means the record was evaluated. Read the JSON status for the result.

## History

The original published experiment was labeled v0.1. Here, 1.0 names its two-agent sequence under the corrected scouting objective. Version 2.0 names the three-agent variant. The [archived v0.1 snapshot](archive/README.md) contains the original prompts, decision-oriented checker, reports and raw records for reproducibility. Neither historical pilot evaluates these revised workflows.
