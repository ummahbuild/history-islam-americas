"""Validate Andalus research indices; not historical verification."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def rows(path):
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
def validate(root=ROOT):
    sources = {r["id"] for r in rows(root / "data/sources.jsonl")}
    counts = {}
    for path in sorted((root / "data").glob("andalus_*.jsonl")):
        items = rows(path)
        seen, keys = set(), set()
        for r in items:
            assert r["id"] not in seen, (path, r["id"])
            seen.add(r["id"])
            assert r["review_status"] == "seed"
            refs = r["source_ids"]
            assert len(refs) == len(set(refs)) and set(refs) <= sources, (path,r["id"],refs)
            assert refs or path.stem == "andalus_country_dossiers", (path,r["id"])
            key = tuple(str(r.get(k,"")).casefold().strip() for k in ("name","term","country","country_code","locator","title"))
            assert key not in keys, (path, key)
            keys.add(key)
            assert r["limitation"].strip()
        counts[path.name] = len(items)
    assert len(counts) == 8, counts
    return counts
if __name__ == "__main__":
    print(validate())
