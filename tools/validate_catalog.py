"""Validate VocaMinder location master JSON. Python 3, no dependencies."""
import json
import re
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1] / "india"
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
LANG = re.compile(r"[a-z]{2,3}(?:-[A-Z][a-z]{3})?-[A-Z]{2}")

def load(path):
    obj = json.loads(path.read_text(encoding="utf-8"))
    assert obj["schemaVersion"] == 1, path
    assert obj["catalogComplete"] is True, path
    return obj

def check_rows(rows):
    assert rows
    assert len({r["id"] for r in rows}) == len(rows)
    assert len({r["lgdCode"] for r in rows}) == len(rows)
    for row in rows:
        assert SLUG.fullmatch(row["id"]) and len(row["id"]) <= 80, row
        assert type(row["lgdCode"]) is int and row["lgdCode"] > 0, row
        for field in ("name", "localName"):
            assert isinstance(row[field], str) and row[field].strip(), row
            assert "\ufffd" not in row[field], row
        assert LANG.fullmatch(row["localNameLanguage"]), row
        assert row["localNameStatus"] in ("existing", "regional-draft", "shared-english", "local-latin", "reviewed"), row

def main():
    root = load(ROOT / "states.json")
    states = root["states"]
    assert root["country"] == "india"
    assert len(states) == root["recordCount"] == 36
    assert Counter(s["regionType"] for s in states) == {"state": 28, "union-territory": 8}
    check_rows(states)
    codes, statuses = set(), Counter()
    for state in states:
        sid = state["id"]
        assert state["language"] == state["localNameLanguage"]
        obj = load(ROOT / sid / "districts.json")
        rows = obj["districts"]
        assert obj["stateId"] == sid and obj["recordCount"] == len(rows)
        check_rows(rows)
        for row in rows:
            assert row["localNameLanguage"] == state["localNameLanguage"]
            assert row["lgdCode"] not in codes, row
            codes.add(row["lgdCode"])
            statuses[row["localNameStatus"]] += 1
    assert len(list(ROOT.glob("*/districts.json"))) == len(states)
    print(f"Valid: {len(states)} regions, {len(codes)} districts; {dict(statuses)}")

if __name__ == "__main__":
    main()
