# Cache Write Policy Simulator

Advanced Computer Architecture semester project: a Python simulator that compares cache write policies across different workloads.

## Features
- Write-through and write-back
- Write-allocate and no-write-allocate
- Set-associative cache with LRU replacement
- Coalescing write buffer
- Hit rate, memory traffic and AMAT analysis
- Interactive demo and unit tests

## Project Structure
| File | Purpose |
|---|---|
| `cache.py` | Core cache simulator |
| `traces.py` | Workload generator |
| `experiments.py` | Runs all policies and saves CSV |
| `optimize.py` | Write buffer comparison |
| `graphs.py` | Generates graphs |
| `main.py` | Interactive demo |
| `test_cache.py` | Unit tests |

## How to Run
```bash
pip install matplotlib
python experiments.py
python graphs.py
python optimize.py
python main.py
python test_cache.py
```

## Key Results (1 KB cache)
- On the write-heavy workload, write-back with no-write-allocate reduced memory traffic by about 73% compared with write-through with no-write-allocate.
- The 8-entry write buffer saved at most 4.6% traffic.
- No single policy was best for every workload.

![AMAT](results/amat.png)
![Write traffic](results/write_traffic.png)

## Limitations
Traces are synthetic, AMAT uses a simplified cost model, and buffer timing and CPU stalls are not modelled.

## Author
Ali Raza, BSCS, Abasyn University Islamabad