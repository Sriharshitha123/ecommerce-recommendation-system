import pandas as pd
from src.candidate_generation import CandidateGenerator

def test_recommendation_excludes_seen_items():
    data = pd.DataFrame({"visitorid":["u1","u1","u2","u2"],"itemid":["a","b","a","c"],"weight":[1.,1.,1.,1.]})
    model = CandidateGenerator().fit(data)
    recs = model.recommend("u1", k=5)
    assert all(r["item_id"] not in {"a","b"} for r in recs)
