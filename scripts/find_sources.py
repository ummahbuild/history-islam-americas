"""Find local source pointers; performs no network calls."""
import argparse
import json
from validate import ROOT,read_records,ACCESS
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--country",help="ISO alpha-2 country code")
    p.add_argument("--query",help="Case-insensitive substring across source metadata")
    p.add_argument("--access",choices=sorted(ACCESS))
    a=p.parse_args()
    for row in read_records(ROOT/"data"/"sources.jsonl"):
        if a.country and a.country.upper() not in row["country_codes"]: continue
        if a.query and a.query.casefold() not in json.dumps(row,ensure_ascii=False).casefold(): continue
        if a.access and row["access_status"]!=a.access: continue
        print(json.dumps(row,ensure_ascii=False))
if __name__=="__main__": main()
