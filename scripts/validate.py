"""Offline seed-data checks; not historical or legal validation."""
import json
import re
from pathlib import Path
from urllib.parse import urlparse
ROOT = Path(__file__).resolve().parents[1]
ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
ACCESS = {"digitized_item", "digitized_collection", "catalogue", "scholarly_lead", "contextual_site", "method_resource"}
REVIEWS = {"seed", "catalogued", "examined", "reviewed"}
SOURCE_KEYS = {"id","title","kind","country_codes","institution","archival_id","url","access_status","rights_note","evidence_note","review_status"}
CONNECTION_KEYS = {"id","from_region","to_region","person_or_context","status","source_ids","limitation"}
CLAIM_KEYS = {"id","statement","claim_type","evidence","counterevidence","review_status","uncertainty","reviewer","review_rationale"}
def read_records(path):
    rows = []
    for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as e:
            raise ValueError(f"{path}:{i}: {e}") from e
        if not isinstance(row, dict):
            raise ValueError(f"{path}:{i}: expected JSON object")
        rows.append(row)
    return rows
def require(condition, label):
    if not condition:
        raise ValueError(label)
def nonempty(value):
    return isinstance(value, str) and bool(value.strip())
def record_ids(rows, keys, label):
    ids = set()
    for row in rows:
        require(set(row) == keys, f"{label}: invalid fields {row.get('id')}")
        rid = row["id"]
        require(isinstance(rid,str) and ID.fullmatch(rid) and rid not in ids, f"{label}: invalid/duplicate id {rid}")
        ids.add(rid)
    return ids
def validate(sources, connections, claims):
    ids = record_ids(sources, SOURCE_KEYS, "sources")
    record_ids(connections, CONNECTION_KEYS, "connections")
    record_ids(claims, CLAIM_KEYS, "claims")
    for s in sources:
        rid = s["id"]
        for key in ["title","kind","institution","url","rights_note","evidence_note"]:
            require(nonempty(s[key]), f"{rid}: missing {key}")
        require(s["archival_id"] is None or nonempty(s["archival_id"]), f"{rid}: archival_id invalid")
        u = urlparse(s["url"])
        require(u.scheme in ("https","http") and bool(u.netloc) and not u.username and not u.password, f"{rid}: invalid URL")
        cc = s["country_codes"]
        require(isinstance(cc,list) and all(isinstance(c,str) and re.fullmatch(r"[A-Z]{2}",c) for c in cc) and len(set(cc))==len(cc), f"{rid}: invalid country codes")
        require(s["access_status"] in ACCESS and s["review_status"] in REVIEWS, f"{rid}: invalid status")
        require(s["review_status"] != "reviewed", f"{rid}: reviewed sources require a review provenance extension; do not promote yet")
    for c in connections:
        for key in ["from_region","to_region","person_or_context","limitation"]:
            require(nonempty(c[key]), f"{c['id']}: missing {key}")
        require(c["status"] in {"documented_origin","reported_origin","contextual","unresolved"}, f"{c['id']}: invalid connection status")
        refs = c["source_ids"]
        require(isinstance(refs,list) and bool(refs) and all(isinstance(r,str) and r in ids for r in refs) and len(set(refs))==len(refs), f"{c['id']}: unknown/duplicate source")
    for c in claims:
        for key in ["statement","uncertainty"]:
            require(nonempty(c[key]), f"{c['id']}: missing {key}")
        require(c["claim_type"] in {"direct","reported","interpretation","context"} and c["review_status"] in REVIEWS, f"{c['id']}: invalid status")
        require(isinstance(c["counterevidence"],list) and all(nonempty(x) for x in c["counterevidence"]), f"{c['id']}: counterevidence invalid")
        require(isinstance(c["evidence"],list) and c["evidence"], f"{c['id']}: evidence required")
        for ref in c["evidence"]:
            require(isinstance(ref,dict) and set(ref)=={"source_id","locator"} and ref["source_id"] in ids and nonempty(ref["locator"]), f"{c['id']}: invalid evidence reference")
        for key in ["reviewer","review_rationale"]:
            require(c[key] is None or nonempty(c[key]), f"{c['id']}: invalid {key}")
            if c["review_status"] == "reviewed":
                require(nonempty(c[key]), f"{c['id']}: reviewed claim requires {key}")
    return len(sources),len(connections),len(claims)
if __name__ == "__main__":
    counts=validate(*(read_records(ROOT/"data"/name) for name in ("sources.jsonl","connections.jsonl","claims.jsonl")))
    print(f"Validated {counts[0]} sources, {counts[1]} connections, {counts[2]} claims. Structural checks only.")
