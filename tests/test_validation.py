import copy
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"scripts"))
from validate import ROOT, read_records, validate
class TestMetadata(unittest.TestCase):
    def setUp(self):
        self.sources=read_records(ROOT/"data/sources.jsonl")
        self.connections=read_records(ROOT/"data/connections.jsonl")
        self.claims=read_records(ROOT/"data/claims.jsonl")
    def test_seed(self):
        self.assertGreater(validate(self.sources,self.connections,self.claims)[0],0)
    def test_duplicate(self):
        with self.assertRaises(ValueError): validate(self.sources+[self.sources[0]],self.connections,self.claims)
    def test_unknown_reference(self):
        bad=copy.deepcopy(self.connections)
        bad[0]["source_ids"]=["not-a-real-id"]
        with self.assertRaises(ValueError): validate(self.sources,bad,self.claims)
    def test_bad_status(self):
        bad=copy.deepcopy(self.sources)
        bad[0]["access_status"]="fabricated"
        with self.assertRaises(ValueError): validate(bad,self.connections,self.claims)
if __name__=="__main__": unittest.main()
