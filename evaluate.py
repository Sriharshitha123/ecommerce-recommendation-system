"""Top-K evaluation with held-out chronological interactions as relevance."""
from collections import defaultdict
from pathlib import Path
import joblib
import numpy as np
from data_pipeline import load_events, temporal_split
ROOT = Path(__file__).resolve().parents[1]

def precision_recall_ndcg(recommended, relevant, k):
    rec = recommended[:k]
    if not relevant:
        return None, None, None
    hits = [1 if x in relevant else 0 for x in rec]
    precision = sum(hits) / k
    recall = sum(hits) / len(relevant)
    dcg = sum(hit / np.log2(i + 2) for i, hit in enumerate(hits))
    ideal = sum(1 / np.log2(i + 2) for i in range(min(len(relevant), k)))
    return precision, recall, dcg / ideal if ideal else 0.0

def main():
    events = load_events(ROOT / "data/raw/events.csv")
    train, val, test = temporal_split(events)
    model = joblib.load(ROOT / "artifacts/recommendation_model.joblib")
    heldout = defaultdict(set)
    for uid, item in test[["visitorid", "itemid"]].itertuples(index=False, name=None):
        heldout[str(uid)].add(str(item))
    results = []
    # Evaluation users must have at least one training interaction to test personalization.
    users = [u for u in heldout if u in model.user_items]
    for uid in users:
        recs = [r["item_id"] for r in model.recommend(uid, k=10)]
        p, r, n = precision_recall_ndcg(recs, heldout[uid], 10)
        results.append((p, r, n))
    if not results:
        print("No eligible test users found; verify split and data.")
        return
    arr = np.array(results)
    print(f"Evaluated users: {len(arr)}")
    print(f"Precision@10: {arr[:,0].mean():.6f}")
    print(f"Recall@10:    {arr[:,1].mean():.6f}")
    print(f"NDCG@10:      {arr[:,2].mean():.6f}")
if __name__ == "__main__":
    main()
