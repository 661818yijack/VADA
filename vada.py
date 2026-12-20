"""Check one recorded scouting cycle. No network, models or downstream advice."""
import argparse
import hashlib
import json
from pathlib import Path

ROUTES = {
    "1.0": (("A1", "B1", "A2", "B2", "A3"),),
    "2.0": (("D1", "Yin", "Yang", "D2"), ("D1", "Yang", "Yin", "D2")),
}
ADAPTIVE = {"1.0": {"B2"}, "2.0": {"Yin", "Yang"}}
MIN_SECONDS = 300


def require(test, message):
    if not test:
        raise ValueError(message)


def words(value):
    return isinstance(value, str) and value.strip() == value and bool(value)


def fields(obj, names, where):
    require(isinstance(obj, dict) and set(obj) == set(names), f"Invalid fields in {where}")


def names(values, where):
    require(isinstance(values, list) and all(map(words, values)), where)
    require(len(values) == len(set(values)), f"Duplicate in {where}")
    return set(values)


def number(value, label, minimum=1):
    require(type(value) is int and value >= minimum, label)
    return value


def check_brief(brief):
    fields(brief, ["id", "question", "exclude", "topics", "max_cycles", "budget_seconds"], "brief")
    require(words(brief["id"]) and words(brief["question"]), "Invalid brief")
    names(brief["exclude"], "exclude")
    topics = brief["topics"]
    require(isinstance(topics, dict) and topics and all(map(words, topics)), "Missing topics")
    for key, item in topics.items():
        fields(item, ["ask", "requires"], key)
        require(all(map(words, item.values())), f"Empty evidence requirement for {key}")
    for key in ("max_cycles", "budget_seconds"):
        number(brief[key], key)
    return topics


def fingerprint(brief, targets):
    topics = check_brief(brief)
    require(isinstance(targets, dict) and all(words(k) and words(v)
            for k, v in targets.items()), "Invalid target map")
    if targets:
        require(set(targets.values()) == set(topics), "Include every topic or its gap ID")
    payload = json.dumps([brief, targets], sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode()).hexdigest()


def check_flow(run, targets, duration):
    version = run["version"]
    require(words(version) and version in ROUTES, "Unknown workflow version")
    stages = run["completed"]
    names(stages, "completed")
    require(any(tuple(stages) == seq[:len(stages)] for seq in ROUTES[version]),
            "Invalid stage order")
    expansions = run["expansions"]
    require(isinstance(expansions, dict) and set(expansions) <= ADAPTIVE[version],
            "Invalid expansion roles")
    if expansions:
        require(targets, "Empty expansion")
        require(("D1" if version == "2.0" else "A2") in stages,
                "Missing expansion input")
    for role in ADAPTIVE[version]:
        rounds = expansions.get(role, [])
        require(isinstance(rounds, list), "Expected completed rounds")
        total = 0
        for row in rounds:
            fields(row, ["seconds", "covered"], role)
            require(total < MIN_SECONDS, f"Extra round for {role}")
            require(names(row["covered"], role) == set(targets),
                    f"Incomplete target coverage for {role}")
            total += number(row["seconds"], role)
        require(total <= duration, "Expansion exceeds elapsed time")
        require((role in stages) == (total >= MIN_SECONDS), f"Invalid completion for {role}")
    return tuple(stages) in ROUTES[version]


def check_answers(answers, topics, sources):
    fields(answers, topics, "answers")
    require(isinstance(sources, dict) and all(words(k) and words(v)
            for k, v in sources.items()), "Invalid source index")
    retained, used, gaps = set(), set(), {}
    for topic, item in answers.items():
        fields(item, ["state", "facts", "gap"], topic)
        state, facts, gap = item["state"], item["facts"], item["gap"]
        require(state in ("covered", "partial", "conflict", "unknown"), "Invalid topic state")
        require(isinstance(facts, list), "Expected a factual record list")
        require(bool(facts) == (state != "unknown"), f"Inconsistent facts for {topic}")
        if state == "covered":
            require(gap is None, f"Covered topic with a gap in {topic}")
        else:
            require(words(gap), f"Unexplained gap in {topic}")
            gaps[topic] = state
        if state == "conflict":
            require(len(facts) >= 2, f"Missing side of conflict in {topic}")
        for fact in facts:
            fields(fact, ["claim", "refs", "limits"], topic)
            require(words(fact["claim"]) and words(fact["limits"]), f"Missing text for {topic}")
            claim = " ".join(fact["claim"].split())
            require(claim not in retained, f"Repeated claim in {topic}")
            retained.add(claim)
            refs = names(fact["refs"], "refs")
            require(refs and refs <= sources.keys(), f"Missing source for {topic}")
            used.update(refs)
    require(used == sources.keys(), "Move unused sources to the audit log")
    return len(retained), gaps


def review(brief, targets, run):
    """Apply structural checks to supplied evidence judgments. See docs/evaluation.md."""
    expected = fingerprint(brief, targets)
    topics = brief["topics"]
    fields(run, ("input_sha256", "version", "cycle", "elapsed_seconds", "completed", "prior_seconds",
                 "expansions", "sources", "answers", "audit"), "scout record")
    require(run["input_sha256"] == expected, "Frozen brief or target inventory changed")
    cycle = number(run["cycle"], "cycle")
    elapsed = number(run["elapsed_seconds"], "elapsed_seconds", 0)
    require(cycle <= brief["max_cycles"], "Cycle beyond cap")
    prior = number(run["prior_seconds"], "prior_seconds", 0)
    require((cycle == 1 and prior == 0) or (cycle > 1 and prior >= (cycle - 1) * MIN_SECONDS),
            "Inconsistent prior cycle time")
    require(prior <= elapsed, "Elapsed time moved backwards")
    if cycle > 1:
        require(brief["budget_seconds"] - prior >= MIN_SECONDS,
                "Previous cycle left insufficient expansion time")
    complete = check_flow(run, targets, elapsed - prior)
    count, gaps = check_answers(run["answers"], topics, run["sources"])
    audit = run["audit"]
    checks = ("search_protocol", "scope", "support", "deduplicated",
              "contradictions_preserved", "evidence_only")
    fields(audit, checks, "audit")
    require(all(type(x) is bool or x is None for x in audit.values()), "Invalid audit value")
    issues = [k for k in checks if audit[k] is not True]
    time_up = elapsed >= brief["budget_seconds"]
    cycle_up = cycle == brief["max_cycles"]
    if elapsed > brief["budget_seconds"]:
        status = "OVER_BUDGET"
    elif not complete:
        status = "INTERRUPTED"
    elif issues:
        status = "UNVERIFIED"
    elif not gaps:
        status = "SUFFICIENT"
    elif cycle_up or brief["budget_seconds"] - elapsed < MIN_SECONDS:
        status = "LIMIT_REACHED"
    else:
        status = "OPEN_GAPS"
    return {
        "status": status, "complete_cycle": complete,
        "time_limit_reached": time_up, "last_allowed_cycle": cycle_up,
        "reported_covered": len(topics) - len(gaps), "required": len(topics),
        "retained_claims": count, "gaps": gaps, "unverified_checks": issues
    }


def unique_keys(pairs):
    obj = {}
    for k, v in pairs:
        require(k not in obj, f"Repeated JSON key: {k}")
        obj[k] = v
    return obj


def load(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", type=Path)
    parser.add_argument("targets", type=Path)
    parser.add_argument("record", nargs="?", type=Path,
                        help="omit to print only the input fingerprint before expansion")
    args = parser.parse_args()
    try:
        brief, targets = load(args.brief), load(args.targets)
        if args.record is None:
            report = {"input_sha256": fingerprint(brief, targets)}
        else:
            report = review(brief, targets, load(args.record))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2, ensure_ascii=False))
