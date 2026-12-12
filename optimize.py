from collections import OrderedDict
from cache import Cache, WORD
from traces import TRACES

class BufferedCache(Cache):
    """Write-through cache + coalescing write buffer"""
    def __init__(self, entries=4, write_allocate=False, **kw):
        super().__init__(write_back=False, write_allocate=write_allocate, **kw)
        self.entries = entries
        self.buffer = OrderedDict()   # block number -> pending word addresses

    def drain(self, block_no):
        words = self.buffer.pop(block_no)
        self.mem_writes += len(words) * WORD

    def access(self, op, addr):
        block_no = addr // self.block
        in_cache = block_no // self.num_sets in self.sets[block_no % self.num_sets]
        if op == "R" and not in_cache and block_no in self.buffer:
            self.drain(block_no)      # stale data se bachne ke liye
        before = self.mem_writes
        super().access(op, addr)
        if op == "W":
            self.mem_writes = before  # foran memory mein nahi, buffer mein
            if block_no not in self.buffer:
                if len(self.buffer) == self.entries:
                    self.drain(next(iter(self.buffer)))
                self.buffer[block_no] = set()
            self.buffer[block_no].add(addr)

    def flush(self):
        for block_no in list(self.buffer):
            self.drain(block_no)

def traffic(c, trace):
    for op, addr in trace:
        c.access(op, addr)
    c.flush()
    return c.mem_reads + c.mem_writes

for name, trace in TRACES.items():
    results = {
        "WT+NWA": traffic(Cache(write_back=False, write_allocate=False), trace),
        "WT+WA": traffic(Cache(write_back=False), trace),
        "WB+NWA": traffic(Cache(write_allocate=False), trace),
        "WB+WA": traffic(Cache(), trace),
        "BUF-4": traffic(BufferedCache(entries=4), trace),
        "BUF-8": traffic(BufferedCache(entries=8), trace),
    }
    base = results["WT+NWA"]
    saved = 100 * (base - results["BUF-8"]) / base
    best = min(results, key=results.get)
    print(name, results)
    print(f"   BUF-8 saves {saved:.1f}% vs WT+NWA | best: {best}")