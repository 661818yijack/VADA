# Company pilot messages

Agent messages in execution order. The public archive combines individual rank files into rankings.json and places group notes in this folder. The prompts preserve the original file labels.

## A1

VADA A1. Only work in hunt5/ under cwd. No prior reports. Independent web research as of 19 Dec 2026: Top 10 distinct ways a company with one owner, zero employees can earn US$10M company revenue Jan–Dec 2027 worldwide. AI, vendors and occasional contractors allowed, no permanent outsourced workforce. Existing product/distribution allowed. No ARR, GMV, bookings, exits, profit or multi-year substitution. Five decisions: route selection, dollar/unit economics, observed paid demand, solo feasibility and precedent, downside and next validation. Discover and rank >=8 distinct documents by web listings only. Score relevance/reliability/actionable detail each 0–3, ties relevance then unmet coverage. Save ordered titles URLs scores in hunt5/A1-rank.json before opening and message root. Then open ONLY top 5, no replacements. Save concise findings, evidence URLs, exact metrics/limitations, exploratory 10 candidate routes, gaps and next tests in hunt5/A1.md. No other agents. Report when done.

## B standby

You are persistent B for VADA. Wait for A1. Only acknowledge and stop now without doing research.

## B1

Read hunt5/A1.md and A1-rank.json first, then do the same task. VADA B1. Only work in hunt5/ under cwd. No other prior reports. Independent web research as of 19 Dec 2026: Top 10 distinct ways a company with one owner, zero employees can earn US$10M company revenue Jan–Dec 2027 worldwide. AI, vendors and occasional contractors allowed, no permanent outsourced workforce. Existing product/distribution allowed. No ARR, GMV, bookings, exits, profit or multi-year substitution. Five decisions: route selection, dollar/unit economics, observed paid demand, solo feasibility and precedent, downside and next validation. Discover and rank >=8 distinct documents by web listings only. Score relevance/reliability/actionable detail each 0–3, ties relevance then unmet coverage. Save ordered titles URLs scores in hunt5/B1-rank.json before opening and message root. Then open ONLY top 5, no replacements. Save concise findings, evidence URLs, exact metrics/limitations, exploratory 10 candidate routes, gaps and next tests in hunt5/B1.md. No other agents. Report when done.

## A2

Read B1.md and B1-rank.json under hunt5, repeat your original simple prompt unchanged as A2, save hunt5/A2.md and hunt5/A2-rank.json. No prior hunts outside hunt5. Send ranking before opens as before.

## B2

Read A2.md and A2-rank.json in hunt5. Execute VADA B2, one adaptive turn for MINIMUM 300 seconds of active research using actual time.time()/date +%s after reading. No idle padding. Same original $10M objective, scope and evidence cutoff. No consulting earlier reports outside hunt5. Classify ALL accumulated A1 B1 A2 findings into distinct related in-scope groups, preserve contradictions and map changes. Freeze group list each round. FOR EACH GROUP use actual web search listings to rank >=8 distinct relevant reliable documents (0–3 each relevance, reliability, actionable detail, ties relevance then unmet coverage). Save ordered titles URLs scores on disk BEFORE opening. Open ONLY top 5 per group, no replacements. Batch calls as useful. Log read/blocked, evidence URLs, limitations, gaps per finding with IDs. Prefer concrete evidence suitable for all five original decisions including unit price, observed sales or annual revenue in completed periods and one-person operator terms. After every group is finished merge and deduplicate, send brief round totals. Then if elapsed <300s reclassify with new findings and repeat a full fresh round. Check clock at round boundaries. When >=300s after a full round finish, no further agents. Keep logs in hunt5/B2/, write concise hunt5/B2.md summarizing strongest observed data per candidate with URLs, 10 routes, decision changes and next action, coverage limits, elapsed and counts. Make notes easy for coordinator to inspect. Do not store large raw source texts. Only original evidence, no inventing missing metrics.

## A3

A3: read all B2 work in hunt5/B2.md and hunt5/B2/ (process all rankings and merged evidence logs including gaps; no need to reopen them). Do not read coordinator files. Repeat your same original simple one-pass A1 task with no nested loops or timer. Save A3-rank.json before opening and message root. Then scout only those 5 and save A3.md under hunt5. Include ten routes and five decisions. No other research outside the original scope.
