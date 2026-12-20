"""Offline regression checks. Run from a clean checkout with Python 3.10+."""
import csv
import json
import shutil
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path
from vada import review

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
ROOT = Path(__file__).resolve().parent


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


sample = read("examples/handoff.json")
assert review(sample) == "HANDOFF"
assert review(read("examples/company.json")) == "CONDITIONAL"
for change, result in [
    ({"other_gaps": []}, "HALT_CANDIDATE"),
    ({"rounds_seconds": [299]}, "CONDITIONAL"),
    ({"rounds_seconds": [300]}, "HANDOFF"),
    ({"round_complete": False}, "CONDITIONAL"),
    ({"review_complete": False, "budget_exhausted": False}, "REVIEW"),
    ({"newly_resolved": 1, "budget_exhausted": False}, "CONTINUE"),
    ({"action_changed": True}, "CONDITIONAL"),
    ({"material_change": True}, "CONDITIONAL"),
    ({"research_gaps": ["missing cost"]}, "CONDITIONAL"),
]:
    assert review(sample | change) == result
for change in [{"newly_resolved": -1}, {"rounds_seconds": [300, 2]},
               {"research_gaps": [""]}, {"review_complete": 1}]:
    try:
        review(sample | change)
    except ValueError:
        continue
    raise AssertionError(change)
print("Handoff and boundary checks passed")

album = defaultdict(list)
with (ROOT / "album/Dragonfly-B2-scouting.csv").open(encoding="utf-8-sig") as src:
    for r in csv.DictReader(src):
        group = r["Round"] + "-" + r["Finding"]
        album[group].append(r)
        assert (int(r["Rank"]) <= 5) == (r["Open attempted"] == "1")
        assert (int(r["Rank"]) <= 5) == bool(r["Agent access status"])
        assert sum(int(r[k]) for k in ("Relevance","Reliability","Detail")) == int(r["Total"])
        if r["Open batch logged UTC"]:
            assert r["Ranking time UTC"] <= r["Open batch logged UTC"]
pool = read("album/discovery.json")
assert set(album) == set(pool)
assert sum(map(len, pool.values())) == 330
for group in album.values():
    assert len({x["URL"] for x in group}) >= 8
    assert [int(x["Rank"]) for x in group] == list(range(1,len(group)+1))
    scores = [(int(x["Total"]),int(x["Relevance"])) for x in group]
    assert scores == sorted(scores,reverse=True)
ranks = read("solo/rankings.json")
assert sum(map(len, ranks.values())) == 131
assert len(ranks) == 16
for group in ranks.values():
    scores = [(x["total"],x["relevance"]) for x in group]
    assert scores == sorted(scores,reverse=True)
print("Two evidence archives checked")

with tempfile.TemporaryDirectory() as tmp:
    for folder, script, outputs in [
        ("album","build.py",["VADA-v0.1.html"]),
        ("solo","report.py",["VADA-Five-Hunts.html","scores.csv"]),
    ]:
        path = Path(tmp) / folder
        shutil.copytree(ROOT/folder,path)
        for out in outputs:
            (path/out).unlink()
        subprocess.run([sys.executable,"-B","-X","utf8",script],cwd=path,check=True)
        for out in outputs:
            assert (path/out).read_bytes() == (ROOT/folder/out).read_bytes(), out
print("Both reports and scores reproduced")
