# E-Commerce Recommendation & Candidate Ranking System

BITS Pilani Digital ML Model Engineering Graded Assignment 1 — Option D.

## Dataset
Download Retailrocket's `events.csv` and place it at `data/raw/events.csv`. Dataset source: https://www.kaggle.com/retailrocket/ecommerce-dataset

Required columns: `timestamp`, `visitorid`, `itemid`, `event`. The pipeline maps view/add-to-cart/transaction to interaction weights 1/3/5.

## Setup (Windows PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run
From the project root:
```powershell
python src/train.py
python src/evaluate.py
uvicorn serving.app:app --reload
```
API docs: http://127.0.0.1:8000/docs
Health: http://127.0.0.1:8000/health
Example request:
```json
{"user_id":"12345","k":10}
```
Benchmark (with API running in another terminal):
```powershell
python serving/benchmark.py
```

## Notebooks
Run notebooks in order from the project root. The notebooks are learning/analysis companions; the scripts are the reproducible pipeline.


## Limitations and interpretation
This starter implementation uses weighted popularity and item co-occurrence as a transparent retrieval/ranking baseline. It is not a sophisticated learned ranker. Report only metrics and benchmarks actually produced in your environment. The temporal split is global by timestamp; users/items unseen during training are cold-start cases. Co-occurrence candidate generation can be computationally expensive for users with very long histories; the implementation caps each history at 200 items for pairwise construction.

## Academic integrity
Use this scaffold as a starting point, run it yourself, inspect outputs, understand the code, and revise it. Do not claim experiments, metrics, or conclusions that you have not personally run and verified. Cite the dataset and any external sources used in the report.
