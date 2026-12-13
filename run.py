"""Run from the repository root: python run.py"""
import csv
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
if not __debug__ or os.getenv("PYTHONOPTIMIZE"):
    sys.exit("Use normal Python without -O or PYTHONOPTIMIZE.")
out = Path("results")
out.mkdir(exist_ok=True)
with (out / "run.txt").open("w", encoding="utf8") as log:
    for args in [["-m", "unittest", "-v"], ["experiment.py", str(out)]]:
        with subprocess.Popen([sys.executable, "-u", *args], stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, text=True) as proc:
            for line in proc.stdout:
                print(line, end="", flush=True)
                log.write(line)
            if proc.wait():
                sys.exit("Failed. Check results/run.txt")
def rows(file):
    with (out / file).open(encoding="utf8") as f:
        return list(csv.DictReader(f))
raw, summary = rows("raw.csv"), rows("summary.csv")
assert len(raw)==324 and len(summary)==108
payload = dict(raw=raw, summary=summary, env=json.loads((out/"environment.json").read_text()))
(out/"measurement.json").write_text(json.dumps(payload,ensure_ascii=False),encoding="utf8")
print("DONE: results/measurement.json")
