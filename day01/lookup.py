import json
from pathlib import Path

docs = json.loads(Path(__file__).with_name("pack.json").read_text(encoding="utf-8"))


def find_section(docs, workspace, code, section):
    # Match both workspace and code, then look up the section.
    raise NotImplementedError


assert len(docs) == 50
assert find_section(docs, "Cedar", "P01", "setup") == "Open P01 and select Cedar mode 11."
assert find_section(docs, "Pine", "P01", "setup") == "Open P01 and select Pine mode 36."
assert find_section(docs, "Cedar", "P99", "setup") is None
assert find_section(docs, "Oak", "P01", "setup") is None
print("Four lookup checks passed")
