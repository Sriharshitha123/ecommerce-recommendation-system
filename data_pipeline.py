"""Data loading, cleaning, event weighting, and chronological splitting."""
from pathlib import Path
import pandas as pd


EVENT_WEIGHTS = {"view": 1.0, "addtocart": 3.0, "transaction": 5.0}

def load_events(path: str | Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    required = {"timestamp", "visitorid", "itemid", "event"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"events file missing required columns: {sorted(missing)}")
    df = df.dropna(subset=["timestamp", "visitorid", "itemid", "event"]).copy()
    df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms", errors="coerce")
    df = df.dropna(subset=["timestamp"])
    df["visitorid"] = df["visitorid"].astype(str)
    df["itemid"] = df["itemid"].astype(str)
    df["event"] = df["event"].astype(str).str.lower()
    df = df.drop_duplicates(subset=["timestamp", "visitorid", "itemid", "event"])
    df["weight"] = df["event"].map(EVENT_WEIGHTS).fillna(1.0)
    return df.sort_values("timestamp").reset_index(drop=True)

def temporal_split(df: pd.DataFrame, train_ratio: float = .70, val_ratio: float = .15):
    """Global chronological split; preserves future interactions in held-out partitions."""
    if not (0 < train_ratio < 1 and 0 < val_ratio < 1 and train_ratio + val_ratio < 1):
        raise ValueError("train_ratio and val_ratio must be positive and sum to less than 1")
    n = len(df)
    train_end = int(n * train_ratio)
    val_end = int(n * (train_ratio + val_ratio))
    return df.iloc[:train_end].copy(), df.iloc[train_end:val_end].copy(), df.iloc[val_end:].copy()
