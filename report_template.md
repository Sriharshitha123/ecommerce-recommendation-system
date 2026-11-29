# E-Commerce Recommendation & Candidate Ranking System
**BITS Pilani WILP — ML Model Engineering — Graded Assignment 1 (Option D)**

## 1. Executive Summary
[Write after running the pipeline. Summarize objective, approach, and actual results.]

## 2. Problem Formulation
Recommend unseen products to a user using historical interactions. Candidate retrieval and ranking are evaluated as top-K recommendation.
## 3. Dataset & Exploratory Analysis
[Dataset source, number of rows/users/items, event distribution, sparsity, plots and observations.]
## 4. Preprocessing and Leakage Prevention
[Cleaning, interaction weights, timestamp sorting, temporal split cutoffs. Explain that preprocessing/model fit uses train only.]
## 5. Baseline and Recommendation Method
[Describe popularity baseline and co-occurrence method. Explain candidate generation and ranking score.]
## 6. Evaluation
| Model | Precision@10 | Recall@10 | NDCG@10 |
|---|---:|---:|---:|
| Popularity baseline | [actual] | [actual] | [actual] |
| Proposed model | [actual] | [actual] | [actual] |
[Include methodology and actual outputs only; note users excluded/eligible count.]
## 7. System Architecture & Serving
[Architecture figure, endpoints, request/response schema, model artifact separation, validation/errors.]
## 8. Profiling
| Requests | p50 (ms) | p95 (ms) | p99 (ms) | Throughput |
|---:|---:|---:|---:|---:|
| 150 | [measured] | [measured] | [measured] | [measured] |
## 9. Monitoring, Drift & Reliability
[PSI/KS proposal, system metrics, alert thresholds chosen and justified, fallback behavior.]
## 10. Limitations and Conclusion
[Cold start, sparsity, data limitations, next steps.]
## GitHub Repository
[Insert public repository URL]
