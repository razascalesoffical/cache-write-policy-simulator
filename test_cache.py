import unittest
from cache import Cache

def run(ops, **kw):
    c = Cache(size=64, block=16, ways=2, **kw)
    for op, addr in ops:
        c.access(op, addr)
    c.flush()
    return c

class TestCache(unittest.TestCase):
    def test_second_read_hits(self):
        c = run([("R", 0), ("R", 4)])
        self.assertEqual((c.hits, c.misses), (1, 1))

    def test_write_through_writes_every_time(self):
        c = run([("W", 0)] * 3, write_back=False)
        self.assertEqual(c.mem_writes, 12)

    def test_write_back_writes_block_once(self):
        c = run([("W", 0)] * 3, write_back=True)
        self.assertEqual(c.mem_writes, 16)

    def test_no_write_allocate_skips_cache(self):
        c = run([("W", 0), ("R", 0)], write_allocate=False)
        self.assertEqual(c.misses, 2)

    def test_lru_eviction(self):
        c = run([("R", 0), ("R", 32), ("R", 0), ("R", 64), ("R", 0), ("R", 32)])
        self.assertEqual((c.hits, c.misses), (2, 4))

if __name__ == "__main__":
    unittest.main()