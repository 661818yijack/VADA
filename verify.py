"""Run the current contract tests and the isolated historical replay."""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check_links():
    for folder in (".", "docs", "examples", "archive"):
        for path in (ROOT / folder).glob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if link.startswith(("https://", "http://")):
                    continue
                file, _, anchor = link.partition("#")
                target = path.parent / file if file else path
                if not target.is_file():
                    raise ValueError(f"Missing link in {path.name}: {link}")
                if anchor:
                    headings = re.findall(r"^#+ (.*)$", target.read_text(encoding="utf-8"), re.M)
                    ids = {re.sub(r"[^\w -]", "", s.lower()).replace(" ", "-") for s in headings}
                    if anchor not in ids:
                        raise ValueError(f"Missing heading in {path.name}: {link}")


if __name__ == "__main__":
    check_links()
    print("Local documentation links checked", flush=True)
    python = [sys.executable, "-B", "-X", "utf8"]
    subprocess.run(python + ["-m", "unittest", "-v", "test_scout"], cwd=ROOT, check=True)
    print("Checking archived v0.1 separately", flush=True)
    replay = subprocess.run(python + ["verify.py"], cwd=ROOT / "archive" / "v0.1",
                            check=True, stdout=subprocess.PIPE, text=True, encoding="utf-8")
    if "Both reports and scores reproduced" not in replay.stdout:
        raise RuntimeError("Historical replay did not finish")
    print("Both original pilot reports and the score matrix reproduced byte for byte")
