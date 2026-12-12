from collections import OrderedDict

WORD = 4  # CPU ek write mein 4 bytes likhta hai

class Cache:
    def __init__(self, size=1024, block=16, ways=2, write_back=True, write_allocate=True):
        self.block, self.ways = block, ways
        self.num_sets = size // (block * ways)
        self.write_back = write_back
        self.write_allocate = write_allocate
        self.sets = [OrderedDict() for _ in range(self.num_sets)]  # tag -> dirty
        self.hits = self.misses = 0
        self.mem_reads = self.mem_writes = 0  # bytes

    def access(self, op, addr):
        block_no = addr // self.block
        s = self.sets[block_no % self.num_sets]
        tag = block_no // self.num_sets
        is_write = op == "W"

        if tag in s:
            self.hits += 1
            s.move_to_end(tag)                  # LRU: abhi use hua
        else:
            self.misses += 1
            if is_write and not self.write_allocate:
                self.mem_writes += WORD         # cache bypass
                return
            if len(s) == self.ways:             # set full, evict
                _, dirty = s.popitem(last=False)
                if dirty:
                    self.mem_writes += self.block
            self.mem_reads += self.block
            s[tag] = False

        if is_write:
            if self.write_back:
                s[tag] = True                   # memory baad mein update
            else:
                self.mem_writes += WORD         # foran memory update

    def flush(self):                            # end pe dirty blocks likho
        for s in self.sets:
            for tag, dirty in s.items():
                if dirty:
                    self.mem_writes += self.block
                    s[tag] = False

if __name__ == "__main__":
    for wb in (False, True):
        for wa in (False, True):
            c = Cache(write_back=wb, write_allocate=wa)
            for _ in range(100):
                c.access("W", 0)
            c.flush()
            print("WB" if wb else "WT", "WA" if wa else "NWA",
                  c.hits, c.misses, c.mem_reads, c.mem_writes)