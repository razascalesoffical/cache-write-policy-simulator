import csv, os
from cache import Cache
from traces import TRACES

POLICIES = {
    "WT+NWA": (False, False),
    "WT+WA":  (False, True),
    "WB+NWA": (True,  False),
    "WB+WA":  (True,  True),
}
HIT_TIME = 1    # cycles per access
WORD_COST = 10  # cycles per 4-byte memory transfer (assumption)

def run(trace, size, wb, wa):
    c = Cache(size=size, write_back=wb, write_allocate=wa)
    for op, addr in trace:
        c.access(op, addr)
    c.flush()
    n = len(trace)
    traffic = c.mem_reads + c.mem_writes
    amat = HIT_TIME + (traffic / 4) * WORD_COST / n
    return {"hit_rate": round(100 * c.hits / n, 2),
            "read_bytes": c.mem_reads,
            "write_bytes": c.mem_writes,
            "amat": round(amat, 2)}

rows = []
for size in (512, 1024, 4096):
    for tname, trace in TRACES.items():
        for pname, (wb, wa) in POLICIES.items():
            rows.append({"size": size, "trace": tname, "policy": pname,
                         **run(trace, size, wb, wa)})

os.makedirs("results", exist_ok=True)
with open("results/results.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys())
    w.writeheader()
    w.writerows(rows)

for r in rows:
    if r["size"] == 1024:
        print(f'{r["trace"]:12} {r["policy"]:7} hit={r["hit_rate"]:6}% '
              f'R={r["read_bytes"]:7} W={r["write_bytes"]:7} AMAT={r["amat"]}')