import random

MEM = 64 * 1024  # 64 KB memory

def make(pattern, write_ratio, n=10000, seed=1):
    rng = random.Random(seed)
    trace = []
    for i in range(n):
        if pattern == "sequential":
            addr = (i * 4) % MEM
        elif pattern == "random":
            addr = rng.randrange(0, MEM, 4)
        else:  # hotspot
            limit = 512 if rng.random() < 0.9 else MEM
            addr = rng.randrange(0, limit, 4)
        op = "W" if rng.random() < write_ratio else "R"
        trace.append((op, addr))
    return trace

TRACES = {
    "sequential":  make("sequential", 0.3),
    "random":      make("random", 0.3),
    "hotspot":     make("hotspot", 0.3),
    "read_heavy":  make("hotspot", 0.05),
    "write_heavy": make("hotspot", 0.7),
}

if __name__ == "__main__":
    for name, t in TRACES.items():
        writes = sum(1 for op, _ in t if op == "W")
        print(f"{name:12} total={len(t)} writes={writes}")