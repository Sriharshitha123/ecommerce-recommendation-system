from pydantic import BaseModel, Field
class RecommendRequest(BaseModel):
    user_id: str = Field(min_length=1, max_length=100)
    k: int = Field(default=10, ge=1, le=50)
class Recommendation(BaseModel):
    item_id: str
    score: float
class RecommendResponse(BaseModel):
    user_id: str
    recommendations: list[Recommendation]
