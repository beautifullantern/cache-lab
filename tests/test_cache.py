import unittest

from cache_lab import FIFOCache, LFUCache, LRUCache, simulate


class CachePolicyTests(unittest.TestCase):
    def test_lru_evicts_oldest_access(self):
        cache = LRUCache(2)
        self.assertFalse(cache.access("A"))
        self.assertFalse(cache.access("B"))
        self.assertTrue(cache.access("A"))
        self.assertFalse(cache.access("C"))
        self.assertIn("A", cache.items)
        self.assertNotIn("B", cache.items)

    def test_lfu_evicts_lowest_frequency(self):
        cache = LFUCache(2)
        cache.access("A")
        cache.access("A")
        cache.access("B")
        cache.access("C")
        self.assertIn("A", cache.items)
        self.assertNotIn("B", cache.items)

    def test_fifo_evicts_insert_order(self):
        cache = FIFOCache(2)
        cache.access("A")
        cache.access("B")
        self.assertTrue(cache.access("A"))
        cache.access("C")
        self.assertNotIn("A", cache.items)
        self.assertIn("B", cache.items)

    def test_simulation_result(self):
        result = simulate("lru", 2, ["A", "B", "A", "C", "A"])
        self.assertEqual(result.hits, 2)
        self.assertEqual(result.misses, 3)
        self.assertAlmostEqual(result.hit_rate, 0.4)


if __name__ == "__main__":
    unittest.main()
