from collections import OrderedDict
from dataclasses import dataclass


@dataclass(frozen=True)
class SimulationResult:
    policy: str
    capacity: int
    hits: int
    misses: int

    @property
    def hit_rate(self) -> float:
        total = self.hits + self.misses
        return 0.0 if total == 0 else self.hits / total


class LRUCache:
    def __init__(self, capacity: int):
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self.capacity = capacity
        self.items: OrderedDict[str, None] = OrderedDict()

    def access(self, key: str) -> bool:
        hit = key in self.items
        if hit:
            self.items.move_to_end(key)
        else:
            if len(self.items) >= self.capacity:
                self.items.popitem(last=False)
            self.items[key] = None
        return hit


class LFUCache:
    def __init__(self, capacity: int):
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self.capacity = capacity
        self.items: dict[str, tuple[int, int]] = {}
        self.clock = 0

    def access(self, key: str) -> bool:
        self.clock += 1
        if key in self.items:
            count, _ = self.items[key]
            self.items[key] = (count + 1, self.clock)
            return True

        if len(self.items) >= self.capacity:
            victim = min(self.items.items(), key=lambda item: (item[1][0], item[1][1]))[0]
            del self.items[victim]

        self.items[key] = (1, self.clock)
        return False


class FIFOCache:
    def __init__(self, capacity: int):
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self.capacity = capacity
        self.items: OrderedDict[str, None] = OrderedDict()

    def access(self, key: str) -> bool:
        if key in self.items:
            return True

        if len(self.items) >= self.capacity:
            self.items.popitem(last=False)
        self.items[key] = None
        return False


def simulate(policy: str, capacity: int, trace: list[str]) -> SimulationResult:
    cache = build_cache(policy, capacity)
    hits = 0
    misses = 0

    for key in trace:
        if cache.access(key):
            hits += 1
        else:
            misses += 1

    return SimulationResult(policy=policy, capacity=capacity, hits=hits, misses=misses)


def build_cache(policy: str, capacity: int):
    if policy == "lru":
        return LRUCache(capacity)
    if policy == "lfu":
        return LFUCache(capacity)
    if policy == "fifo":
        return FIFOCache(capacity)
    raise ValueError("policy must be one of: lru, lfu, fifo")
