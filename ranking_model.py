"""Simple weighted item co-occurrence ranker with popularity fallback."""
from .candidate_generation import CandidateGenerator


class RecommendationRanker(CandidateGenerator):
    """A compact ranker: co-occurrence relevance first, popularity as tie-break/fallback."""
    def recommend(self, user_id, k=10):
        return super().recommend(user_id, k)
