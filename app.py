from pathlib import Path
import joblib
from fastapi import FastAPI, HTTPException
from schemas import RecommendRequest, RecommendResponse
ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "artifacts" / "recommendation_model.joblib"
app = FastAPI(title="E-Commerce Recommendation API", version="1.0.0")
model = None
@app.on_event("startup")
def load_model():
    global model
    if MODEL_PATH.exists():
        model = joblib.load(MODEL_PATH)
@app.get("/health")
def health():
    return {"status": "ok", "model_loaded": model is not None}
@app.post("/recommend", response_model=RecommendResponse)
def recommend(payload: RecommendRequest):
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded. Run src/train.py first.")
    recs = model.recommend(payload.user_id, payload.k)
    return {"user_id": payload.user_id, "recommendations": recs}
