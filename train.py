from pathlib import Path
import joblib
from data_pipeline import load_events, temporal_split
from candidate_generation import CandidateGenerator

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "raw" / "events.csv"
ARTIFACT = ROOT / "artifacts" / "recommendation_model.joblib"

def main():
    if not DATA.exists():
        raise FileNotFoundError(f"Place Retailrocket events.csv at {DATA}")
    events = load_events(DATA)
    train, val, test = temporal_split(events)
    model = CandidateGenerator().fit(train)
    ARTIFACT.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, ARTIFACT)
    print(f"Rows: all={len(events)}, train={len(train)}, validation={len(val)}, test={len(test)}")
    print(f"Model saved to: {ARTIFACT}")
    print("This simple model is trained only on the chronological training partition.")
if __name__ == "__main__":
    main()
