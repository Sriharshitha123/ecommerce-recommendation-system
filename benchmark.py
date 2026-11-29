"""Benchmark the local API with repeated requests. Start API before running."""
import time, statistics
import requests
URL = "http://127.0.0.1:8000/recommend"
PAYLOAD = {"user_id": "1", "k": 10}
N = 150
latencies = []
for _ in range(N):
    start = time.perf_counter()
    response = requests.post(URL, json=PAYLOAD, timeout=10)
    latencies.append((time.perf_counter() - start) * 1000)
    response.raise_for_status()
latencies.sort()
print(f"Requests: {N}")
for p in [50, 95, 99]:
    print(f"p{p}: {latencies[min(len(latencies)-1, int((p/100)*len(latencies)))] :.3f} ms")
print(f"Mean: {statistics.mean(latencies):.3f} ms")
print(f"Throughput approx: {N/(sum(latencies)/1000):.2f} requests/sec (serial client measurement)")
