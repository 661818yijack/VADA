# VADA · Virus-Attacked Dragonfly Algorithm

**Collect enough relevant information to answer a bounded question. Keep unnecessary context out of the handoff.**

VADA scouts. It reports what the evidence supports, where it disagrees, what limits apply and what remains unknown. It does not choose an option, recommend a design, propose actions or plan implementation.

## Dragonfly 01 · Sufficiency

**VADA 3.0 design** · [Dragonfly 01 — Sufficiency Agent](dragonfly-01-sufficiency.html) · Download and open the HTML file in a browser to try the review controls offline.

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

## Dragonfly 02 · Relevance

**VADA 3.0 design** · [Dragonfly 02 — Relevance Agent](dragonfly-02-relevance.html) · Open the downloaded HTML file in a browser to explore the H7 relevance matrix.

Each virus takes one question and reviews every finding. Score direct answers **2**, useful partial information **1** and unrelated findings **0**. A pending judgment **?** calls for missing context. The demo uses the highest completed score per row once all its questions are scored.

```mermaid
flowchart TD
    A["01 · Prepare questions and findings"] --> B["02 · Review each question independently"]
    B --> C{"Any uncertain pairs?"}
    C -->|Yes| D["03 · Hunt for missing context"]
    D --> B
    C -->|No| E["Return the relevance matrix"]
```

## Dragonfly 03 · 时空蜻蜓 · ChronoFly v2

**VADA 3.0 design** · [ChronoFly v2 — Spacetime Dragonfly](dragonfly-03-chronofly.html) · Open the downloaded page to simulate the H7 reliability review offline.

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
