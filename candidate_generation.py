"""Popularity and co-occurrence candidate generation."""
from collections import defaultdict
import pandas as pd


class CandidateGenerator:
    def __init__(self, max_neighbors: int = 100):
        self.max_neighbors = max_neighbors
        self.popularity = {}
        self.user_items = defaultdict(set)
        self.item_neighbors = defaultdict(list)


    def fit(self, train: pd.DataFrame):
        pop = train.groupby("itemid")["weight"].sum().sort_values(ascending=False)
        self.popularity = pop.to_dict()
        self.user_items = defaultdict(set)
        for uid, iid in train[["visitorid", "itemid"]].itertuples(index=False, name=None):
            self.user_items[str(uid)].add(str(iid))
        # Build item co-occurrence counts from user baskets/history. Limit large histories for safety.
        co = defaultdict(lambda: defaultdict(int))
        for items in self.user_items.values():
            items = list(items)[:200]
            for i, a in enumerate(items):
                for b in items[i + 1:]:
                    co[a][b] += 1
                    co[b][a] += 1
        self.item_neighbors = defaultdict(list)
        for item, neighbors in co.items():
            ranked = sorted(neighbors.items(), key=lambda kv: kv[1], reverse=True)[:self.max_neighbors]
            self.item_neighbors[item] = ranked
        return self

    def recommend(self, user_id, k=10):
        seen = self.user_items.get(str(user_id), set())
        scores = defaultdict(float)
        for item in seen:
            for neighbor, count in self.item_neighbors.get(item, []):
                if neighbor not in seen:
                    scores[neighbor] += float(count)
        if not scores:  # cold start or no co-occurrence: popularity fallback
            scores.update({item: score for item, score in self.popularity.items() if item not in seen})
        if scores:
            ranked = sorted(scores.items(), key=lambda kv: (kv[1], self.popularity.get(kv[0], 0)), reverse=True)
        else:
            ranked = sorted(((item, score) for item, score in self.popularity.items() if item not in seen), key=lambda kv: kv[1], reverse=True)
        return [{"item_id": str(item), "score": float(score)} for item, score in ranked[:k]]
