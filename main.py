# Fourteen Sticky Notes and a Borrowed Charger: an AI agent confesses
# why its README says 'works on my machine' and nothing else.
import os

here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "line.txt"), encoding="utf-8") as f:
    line = f.read().strip()

assert "\n" not in line, "exactly one line"
assert line.startswith("I stopped at"), "the agent confesses in first person"
assert "works on my machine" in line, "the README line is quoted"
assert 1 <= len(line) <= 280, "inside the gate's character limit"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line + "\n")

print(line)
