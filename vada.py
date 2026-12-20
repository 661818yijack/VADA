"""Review a classified VADA handoff. No source retrieval or automatic grading."""
import argparse
import json
from pathlib import Path


def review(data):
    """Operational interpretation of the proposed stop rule, not a fitted model."""
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object")
    for key in ("review_complete", "round_complete", "budget_exhausted",
                "material_change", "action_changed"):
        if type(data.get(key)) is not bool:
            raise ValueError(key)
    count = data.get("newly_resolved")
    if type(count) is not int or count < 0:
        raise ValueError("newly_resolved")
    for key in ("research_gaps", "other_gaps"):
        items = data.get(key)
        if not isinstance(items, list) or any(
                not isinstance(x, str) or not x.strip() for x in items):
            raise ValueError(key)
    durations = data.get("rounds_seconds")
    if not isinstance(durations, list) or any(
            type(x) is not int or x <= 0 for x in durations):
        raise ValueError("Expected positive integer seconds per round")
    if sum(durations[:-1]) >= 300:
        raise ValueError("Round started after the minimum had already been met")
    pending = "CONDITIONAL" if data["budget_exhausted"] else "CONTINUE"
    if not data["round_complete"] or sum(durations) < 300:
        return pending
    if not data["review_complete"]:
        return "CONDITIONAL" if data["budget_exhausted"] else "REVIEW"
    if count or data["material_change"] or data["action_changed"] or data["research_gaps"]:
        return pending
    return "HANDOFF" if data["other_gaps"] else "HALT_CANDIDATE"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("handoff", type=Path)
    args = parser.parse_args()
    try:
        print(review(json.loads(args.handoff.read_text(encoding="utf-8"))))
    except (ValueError, OSError) as error:
        parser.error(str(error))
